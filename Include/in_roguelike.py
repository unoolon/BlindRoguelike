from __future__ import annotations
import random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from blind_roguelike import world
from blind_roguelike.player import Player
from blind_roguelike.world import derive_seed, gen_walls, random_free_cell
from blind_roguelike.localization import TEXT
from blind_roguelike.config import WIDTH, HEIGHT, ENEMIES, SEED, LISTEN_RADIUS
import sys
import time

if SEED is not None:
    random.seed(SEED)

# Локализация (RU/EN)
LANG = 'ru'

def t(key):
    return TEXT[LANG][key]

def format_game_time(start_time):
    """Форматирует время игры в формат MM:SS"""
    elapsed = time.time() - start_time
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)
    return t('time_format').format(minutes=minutes, seconds=seconds)

def choose_language():
    global LANG
    try:
        choice = input(TEXT[LANG]['lang_prompt']).strip().lower()
    except EOFError:
        choice = ''
    if choice in ('1', 'en', 'e', 'eng', 'english'):
        LANG = 'en'
    elif choice in ('2', 'ru', 'r', 'rus', 'russian', 'рус', 'русский'):
        LANG = 'ru'
    else:
        # По умолчанию русский
        LANG = 'ru'

# ANSI-раскраска для консоли
ANSI = {'red': '\033[31m', 'reset': '\033[0m'}

def colorize(text, color='red'):
    start = ANSI.get(color, '')
    end = ANSI['reset'] if start else ''
    return f"{start}{text}{end}"

def menu_get_seed():
    current_seed = None
    current_w, current_h = WIDTH, HEIGHT
    while True:
        print(t('menu_title'))
        print(t('menu_start'))
        shown_seed = current_seed if current_seed is not None else t('seed_random')
        print(t('menu_set_seed').format(shown_seed=shown_seed))
        print(t('menu_set_size').format(w=current_w, h=current_h))
        print(t('menu_exit'))
        choice = input(t('menu_prompt')).strip()
        if choice == '1':
            return current_seed, current_w, current_h
        elif choice == '2':
            s = input(t('seed_enter')).strip()
            current_seed = None if s == '' else s
            if current_seed is None:
                print(t('seed_reset'))
            else:
                print(t('seed_set').format(seed=current_seed))
        elif choice == '3':
            try:
                w = input(t('size_w')).strip()
                h = input(t('size_h')).strip()
                if w == '' or h == '':
                    print(t('size_unchanged'))
                    continue
                w = int(w)
                h = int(h)
                w = max(10, min(120, w))
                h = max(8, min(60, h))
                current_w, current_h = w, h
                print(t('size_set').format(w=current_w, h=current_h))
            except ValueError:
                print(t('size_invalid'))
        elif choice == '4':
            print(t('exit'))
            sys.exit(0)
        else:
            print(t('unknown_menu'))

# Попытка использовать модули для чтения клавиш без Enter на Windows
USE_MSVCRT = False
USE_READLINE = False
try:
    import msvcrt
    USE_MSVCRT = True
except Exception:
    try:
        import termios, tty, select  # noqa
        USE_READLINE = True
    except Exception:
        pass

def get_key():
    if not sys.stdin.isatty():
        return input().strip().lower()
    if USE_MSVCRT:
        while True:
            ch = msvcrt.getch()
            if ch in (b'\xe0', b'\x00'):  # спец-клавиши (стрелки)
                ch2 = msvcrt.getch()
                arrows = {b'H': 'w', b'P': 's', b'K': 'a', b'M': 'd'}
                return arrows.get(ch2, '')
            try:
                c = ch.decode('utf-8').lower()
            except Exception:
                c = ''
            return c
    elif USE_READLINE:
        import termios, tty, select  # noqa
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            r, _, _ = select.select([sys.stdin], [], [], None)
            if r:
                c = sys.stdin.read(1).lower()
                return c
            return ''
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
    else:
        try:
            return input().strip().lower()[:1]
        except EOFError:
            return 'q'

def main():
    # Выбор языка в начале каждой игры
    choose_language()
    
    # Меню перед стартом игры
    seed_value, chosen_w, chosen_h = menu_get_seed()
    # Устанавливаем выбранный размер до генерации
    global WIDTH, HEIGHT
    world.WIDTH, world.HEIGHT = WIDTH, HEIGHT = chosen_w, chosen_h
    # Если seed не выбран, генерируем случайный, чтобы можно было повторить мир
    if seed_value is None:
        seed_value = str(random.randrange(1<<63))

    # Инициализируем независимые ГСЧ для разных подсистем
    rng_world   = random.Random(derive_seed(seed_value, 'world'))
    rng_walls   = random.Random(derive_seed(seed_value, 'walls'))
    rng_items   = random.Random(derive_seed(seed_value, 'items'))
    rng_enemies = random.Random(derive_seed(seed_value, 'enemies'))
    rng_moves   = random.Random(derive_seed(seed_value, 'moves'))
    rng_pits    = random.Random(derive_seed(seed_value, 'pits'))

    # Ввод имени персонажа и его предыстории
    print(t('enter_name'), end='')
    player_name = input().strip()
    if player_name == '':
        player_name = t('default_name')
    print(t('enter_backstory'), end='')
    player_backstory = input().strip()
    hero = Player(player_name, player_backstory)
    
    # Засекаем время начала игры
    game_start_time = time.time()

    level_index = 1
    walls = gen_walls(rng_walls)
    player = random_free_cell(walls, rng=rng_world)
    # Инициализация монстров разных типов
    MONSTER_KINDS = ['goblin', 'slime', 'bat', 'skeleton']
    enemies = []  # список словарей: { 'kind': str, 'pos': (x,y), 'state': dict }
    enemy_positions = set()
    for _ in range(ENEMIES):
        pos = random_free_cell(walls, forbidden=enemy_positions | {player}, rng=rng_enemies)
        kind = MONSTER_KINDS[rng_enemies.randrange(len(MONSTER_KINDS))]
        state = {'skip': False} if kind in ['slime', 'skeleton'] else {}
        enemies.append({'kind': kind, 'pos': pos, 'state': state})
        enemy_positions.add(pos)

    # Компас появляется в случайной свободной клетке (не у игрока и не у врагов)
    compass = random_free_cell(walls, forbidden=enemy_positions | {player}, rng=rng_items)
    compass_found = False

    # Снаряжение: броня и оружие на разных свободных клетках
    armor = random_free_cell(walls, forbidden=enemy_positions | {player, compass}, rng=rng_items)
    weapon = random_free_cell(walls, forbidden=enemy_positions | {player, compass, armor}, rng=rng_items)
    armor_found = False
    weapon_found = False

    # Инвентарь
    inventory = []

    # Уровень персонажа и опыт
    player_level = 1
    player_xp = 0

    def xp_needed_for_next_level(level):
        # Простая шкала: 10, 20, 30, ...
        return level * 10

    def grant_xp(amount):
        nonlocal player_xp, player_level
        player_xp += amount
        # Повышение уровня при накоплении
        while player_xp >= xp_needed_for_next_level(player_level):
            player_xp -= xp_needed_for_next_level(player_level)
            player_level += 1
            print(t('level_up').format(name=player_name, level=player_level))

    # Яма (переход на новую локацию)
    pit = random_free_cell(walls, forbidden=enemy_positions | {player, compass, armor, weapon}, rng=rng_pits)

    # Сундуки с лутом
    LOOT_TABLE = ['potion_small', 'potion_large', 'gold_coins', 'ring_strength', 'boots_speed', 'tree_seed']
    rng_chests = random.Random(derive_seed(seed_value, 'chests'))
    chest_positions = []
    chests = {}
    # 1-3 сундука на локацию
    num_chests = rng_chests.randrange(1, 4)
    forbidden_for_chests = enemy_positions | {player, compass, armor, weapon, pit}
    for _ in range(num_chests):
        pos = random_free_cell(walls, forbidden=forbidden_for_chests, rng=rng_chests)
        forbidden_for_chests.add(pos)
        # 1-2 предмета в сундуке
        loot_count = 1 + rng_chests.randrange(2)
        loot = [LOOT_TABLE[rng_chests.randrange(len(LOOT_TABLE))] for __ in range(loot_count)]
        chests[pos] = loot

    deltas = {
        'w': (0, -1),
        's': (0, 1),
        'a': (-1, 0),
        'd': (1, 0),
        # альтернативные
        'ц': (0, -1), 'ы': (0, 1), 'ф': (-1, 0), 'в': (1, 0),  # если раскладка RU
    }

    turn = 0
    print(f"{t('hero_label')}: {player_name}")
    if player_backstory:
        print(f"{t('backstory_label')}: {player_backstory}")
    else:
        print(f"{t('backstory_label')}: {t('backstory_dash')}")
    print("")
    print(t('intro1'))
    print(t('intro2'))
    print(t('intro3'))
    print(t('intro4'))
    print(t('intro5'))
    print(t('intro6'))
    print(t('extra_action'))
    print(t('plant_help'))
    print(f"{t('seed_label')}: {seed_value}")
    print(f"{t('size_label')}: {WIDTH} x {HEIGHT}\n")

    while True:
        turn += 1
        header = t('turn_header').format(turn=turn)
        if compass_found:
            header = f"{header} Координаты игрока: {player[0]},{player[1]}"
        header = f"{header} | {t('level_label')}: {level_index}"
        header = f"{header} | {t('char_level')}: {player_level} ({player_xp} {t('xp_label')})"
        header = f"{header} | {t('time_label')}: {format_game_time(game_start_time)}"
        # На первом ходу показываем использованный seed, если он задан
        if turn == 1 and seed_value is not None:
            header = f"{header}{t('seed_in_header').format(seed=seed_value)}"
        print(header, end='')

        # Проверка столкновения (вдруг враг уже тут)
        if any(e['pos'] == player for e in enemies):
            print(colorize(t('collide_death')))
            return

        print("")  # перенос строки после координат/заголовка

        # Ввод команды
        key = get_key()
        if key == "c":
            print(t("stats").format(hero))
            turn -= 1
            continue
        if key == 'q':
            print(t('press_key_quit'))
            sys.exit(0)

        # Действие/движение игрока
        moved = False
        bump_wall = False
        listened = False
        listen_msg = None

        # Прислушаться (тратит ход)
        if key in ('k', 'л'):
            listened = True

            def dir_name(dx, dy):
                if dx == 0 and dy < 0: return t('dir_n')
                if dx == 0 and dy > 0: return t('dir_s')
                if dy == 0 and dx > 0: return t('dir_e')
                if dy == 0 and dx < 0: return t('dir_w')
                if dx > 0 and dy < 0: return t('dir_ne')
                if dx < 0 and dy < 0: return t('dir_nw')
                if dx > 0 and dy > 0: return t('dir_se')
                if dx < 0 and dy > 0: return t('dir_sw')
                return t('dir_near')

            counts = {}
            nearest = None
            for e in enemies:
                ex, ey = e['pos']
                dx = ex - player[0]
                dy = ey - player[1]
                dist = abs(dx) + abs(dy)  # манхэттен
                if dist <= LISTEN_RADIUS and dist > 0:
                    # нормализуем в 8 направлений по знакам
                    sx = 0 if dx == 0 else (1 if dx > 0 else -1)
                    sy = 0 if dy == 0 else (1 if dy > 0 else -1)
                    dkey = dir_name(sx, sy)
                    counts[dkey] = counts.get(dkey, 0) + 1
                    if nearest is None or dist < nearest:
                        nearest = dist

            if counts:
                parts = [f"{n} {d}" for d, n in counts.items()]
                info = "; ".join(parts)
                if nearest is not None:
                    info += t('nearest_in').format(dist=nearest)
                listen_msg = f"{t('listen_result_prefix')}{info}"
            else:
                listen_msg = t('listen_silent')

        # Движение
        elif key in deltas:
            dx, dy = deltas[key]
            nx, ny = player[0] + dx, player[1] + dy
            if 0 <= nx < WIDTH and 0 <= ny < HEIGHT:
                if (nx, ny) not in walls:
                    player = (nx, ny)
                    moved = True
                else:
                    bump_wall = True
        # Открыть инвентарь (тратит ход)
        elif key in ('i', 'ш'):
            listened = True  # используем общий вывод лога для действий без движения
            items_to_show = inventory[:]
            if not items_to_show:
                listen_msg = f"{t('inventory_title')} {t('inventory_empty')}"
            else:
                display_names = [TEXT[LANG]['item_names'].get(it, it) for it in items_to_show]
                listen_msg = f"{t('inventory_title')} " + ", ".join(display_names)
        # Посадить семечко (тратит ход)
        elif key in ('p', 'з'):
            listened = True
            # Ищем семечко в инвентаре
            if 'tree_seed' not in inventory:
                listen_msg = t('plant_fail_no_seed')
            else:
                # пытаемся посадить в одну из соседних свободных клеток (4 направления)
                planted = False
                for dx, dy in [(0,-1),(0,1),(-1,0),(1,0)]:
                    tx, ty = player[0] + dx, player[1] + dy
                    if 0 <= tx < WIDTH and 0 <= ty < HEIGHT and (tx, ty) not in walls:
                        # сажаем дерево: превращаем клетку в стену
                        walls.add((tx, ty))
                        inventory.remove('tree_seed')
                        listen_msg = t('plant_success')
                        grant_xp(6)
                        planted = True
                        break
                if not planted:
                    listen_msg = t('plant_fail_no_space')

        # Подбор предметов (после действия/перемещения)
        if not compass_found and player == compass:
            compass_found = True
            compass = None
            print(t('found_compass'))
            inventory.append('compass')
            print(t('inv_added').format(item=TEXT[LANG]['item_names']['compass']))
            grant_xp(3)

        if not armor_found and player == armor:
            armor_found = True
            armor = None
            print(t('found_armor'))
            inventory.append('armor')
            print(t('inv_added').format(item=TEXT[LANG]['item_names']['armor']))
            grant_xp(5)

        if not weapon_found and player == weapon:
            weapon_found = True
            weapon = None
            print(t('found_weapon'))
            inventory.append('weapon')
            print(t('inv_added').format(item=TEXT[LANG]['item_names']['weapon']))
            grant_xp(7)

        # Открытие сундука
        if player in chests:
            loot_keys = chests.pop(player)
            print(t('found_chest'))
            # Добавляем лут в инвентарь и формируем строку для вывода
            display_names = []
            for lk in loot_keys:
                inventory.append(lk)
                display_names.append(TEXT[LANG]['loot_names'].get(lk, lk))
                grant_xp(4)
            print(t('opened_chest').format(items=", ".join(display_names)))

        # Провал в яму и переход на новую локацию
        if player == pit:
            print(t('pit_found'))
            level_index += 1
            # Обновляем время начала для нового уровня (время продолжает идти)
            # game_start_time остается тем же, чтобы время накапливалось
            # Перегенерация ресурсов уровня с новым тегом уровня
            level_tag = f"{level_index}"
            rng_walls.seed(derive_seed(seed_value, 'walls'+level_tag))
            rng_items.seed(derive_seed(seed_value, 'items'+level_tag))
            rng_enemies.seed(derive_seed(seed_value, 'enemies'+level_tag))
            rng_world.seed(derive_seed(seed_value, 'world'+level_tag))
            rng_moves.seed(derive_seed(seed_value, 'moves'+level_tag))
            rng_pits.seed(derive_seed(seed_value, 'pits'+level_tag))
            rng_chests.seed(derive_seed(seed_value, 'chests'+level_tag))

            walls = gen_walls(rng_walls)
            player = random_free_cell(walls, rng=rng_world)
            enemies = []
            enemy_positions = set()
            for _ in range(ENEMIES):
                pos = random_free_cell(walls, forbidden=enemy_positions | {player}, rng=rng_enemies)
                kind = MONSTER_KINDS[rng_enemies.randrange(len(MONSTER_KINDS))]
                state = {'skip': False} if kind in ['slime', 'skeleton'] else {}
                enemies.append({'kind': kind, 'pos': pos, 'state': state})
                enemy_positions.add(pos)

            # На новых уровнях предметы появляются снова, но найденные флаги сохраняем как находки инвентаря
            compass = random_free_cell(walls, forbidden=enemy_positions | {player}, rng=rng_items)
            armor = random_free_cell(walls, forbidden=enemy_positions | {player, compass}, rng=rng_items)
            weapon = random_free_cell(walls, forbidden=enemy_positions | {player, compass, armor}, rng=rng_items)
            # Сбросить флаги найденности только если предмета ещё нет в инвентаре
            compass_found = 'compass' in inventory
            armor_found = 'armor' in inventory
            weapon_found = 'weapon' in inventory

            pit = random_free_cell(walls, forbidden=enemy_positions | {player, compass, armor, weapon}, rng=rng_pits)

            # Сгенерировать сундуки на новой локации
            chest_positions = []
            chests = {}
            num_chests = rng_chests.randrange(1, 4)
            forbidden_for_chests = enemy_positions | {player, compass, armor, weapon, pit}
            for _ in range(num_chests):
                pos = random_free_cell(walls, forbidden=forbidden_for_chests, rng=rng_chests)
                forbidden_for_chests.add(pos)
                loot_count = 1 + rng_chests.randrange(2)
                loot = [LOOT_TABLE[rng_chests.randrange(len(LOOT_TABLE))] for __ in range(loot_count)]
                chests[pos] = loot

            # Сообщение о переходе на новый этаж и повышение уровня героя через опыт
            print(t('floor_transition').format(floor=level_index))
            needed_xp = xp_needed_for_next_level(player_level) - player_xp
            if needed_xp < 0:
                needed_xp = 0
            grant_xp(needed_xp)

        # Логи хода
        if listened:
            print(f"  | {listen_msg}")
        elif moved:
            if compass_found:
                print(t('moved_with_coords').format(x=player[0], y=player[1]))
            else:
                print(t('moved_no_coords'))
        elif bump_wall:
            print(t('bump_wall'))
        else:
            print(t('unknown_action'))

        # Ход врагов: разные типы поведения
        def step_enemy(enemy):
            kind = enemy['kind']
            x, y = enemy['pos']
            options = [(0,0), (1,0),(-1,0),(0,1),(0,-1)]
            if kind == 'goblin':
                # Жадно приближается по манхэттену
                best = (x, y)
                best_dist = abs(x - player[0]) + abs(y - player[1])
                rng_moves.shuffle(options)
                for dx, dy in options:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < WIDTH and 0 <= ny < HEIGHT and (nx, ny) not in walls:
                        d = abs(nx - player[0]) + abs(ny - player[1])
                        if d < best_dist:
                            best_dist = d
                            best = (nx, ny)
                return best
            elif kind == 'slime':
                # Двигается через ход
                skip = enemy['state'].get('skip', False)
                enemy['state']['skip'] = not skip
                if skip:
                    return (x, y)
                rng_moves.shuffle(options)
                for dx, dy in options:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < WIDTH and 0 <= ny < HEIGHT and (nx, ny) not in walls:
                        return (nx, ny)
                return (x, y)
            elif kind == 'skeleton':
                # Скелет движется медленно, но целенаправленно к игроку
                # Двигается только через ход, как слизь, но более предсказуемо
                skip = enemy['state'].get('skip', False)
                enemy['state']['skip'] = not skip
                if skip:
                    return (x, y)
                
                # Скелет движется к игроку, но не так агрессивно как гоблин
                px, py = player[0], player[1]
                dx_to_player = px - x
                dy_to_player = py - y
                
                # Выбираем направление к игроку (приоритет горизонтальному движению)
                if abs(dx_to_player) > abs(dy_to_player):
                    # Движемся по горизонтали
                    if dx_to_player > 0:
                        move_options = [(1, 0), (0, 1), (0, -1), (0, 0)]
                    else:
                        move_options = [(-1, 0), (0, 1), (0, -1), (0, 0)]
                else:
                    # Движемся по вертикали
                    if dy_to_player > 0:
                        move_options = [(0, 1), (1, 0), (-1, 0), (0, 0)]
                    else:
                        move_options = [(0, -1), (1, 0), (-1, 0), (0, 0)]
                
                for dx, dy in move_options:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < WIDTH and 0 <= ny < HEIGHT and (nx, ny) not in walls:
                        return (nx, ny)
                return (x, y)
            else:  # bat
                rng_moves.shuffle(options)
                for dx, dy in options:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < WIDTH and 0 <= ny < HEIGHT and (nx, ny) not in walls:
                        return (nx, ny)
                return (x, y)

        new_enemies = []
        enemy_positions = set()
        for enemy in enemies:
            enemy['pos'] = step_enemy(enemy)
            new_enemies.append(enemy)
            enemy_positions.add(enemy['pos'])
        enemies = new_enemies

        # Проверка после хода врагов
        if any(e['pos'] == player for e in enemies):
            killer = next(e for e in enemies if e['pos'] == player)
            kind_name = TEXT[LANG]['enemy_names'].get(killer['kind'], killer['kind'])
            if compass_found:
                print(colorize(t('killed_at').format(turn=turn, enemy=kind_name, name=player_name, x=player[0], y=player[1])))
            else:
                print(colorize(t('killed').format(turn=turn, enemy=kind_name, name=player_name)))
            return

if __name__ == "__main__":
    try:
        while True:
            main()
    except KeyboardInterrupt:
        print(TEXT[LANG]['kb_exit'])