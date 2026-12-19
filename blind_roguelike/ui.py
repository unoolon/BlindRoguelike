import random
import sys
import time
from .config import WIDTH, HEIGHT
from .game import Game
from .localization import TEXT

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

def keypress():
    return get_key().translate(str.maketrans("цыфвлшзйариксгуч", "wasdkipqfhbrcuex"))


def label(item):
    if not item.known:
        return t(item.description)
    names = {**t("item_names"), **t("loot_names")}
    name = names.get(item.key) or t(item.key)
    if item.slot == "weapon":
        info = t("weapon_info").format(item.value, item.accuracy, item.cost)
    elif item.slot:
        info = t(item.slot + "_info").format(item.value)
    elif item.key == "energy":
        info = t("energy_info").format(item.value)
    elif item.key == "antidote":
        info = t("cure")
    elif item.value:
        info = f"+{item.value} HP"
    else:
        return name
    return f"{name} ({info})"


def inventory(p):
    print(t("inventory_title"))
    if not p.inventory:
        print(t("inventory_empty"))
    for n, item in enumerate(p.inventory, 1):
        print(n, "*" if item in p.gear.values() else "-", label(item))


def header(game):
    p = game.player
    line = t("status").format(game.floor, game.turn, p.level, p.xp, p.hp, p.max_hp, p.stamina)
    if p.find("compass"):
        line += " / " + t("coords").format(*p.pos)
    for key, effect in p.effects.items():
        line += f" / {t(key)} {effect.remaining}"
    return line


def render(game):
    for key, args in game.events:
        if key == "inventory":
            inventory(game.player)
        elif key in ("identified", "used", "removed", "equipped"):
            print(t(key).format(label(*args)))
        elif key == "heard":
            print(", ".join(map(t, args)))
        elif key in ("expired", "tick", "afflicted"):
            print(t(key).format(t(args[0]), *args[1:]))
        elif key == "pickup":
            print(t("inv_added").format(item=label(*args)))
        else:
            print(t(key).format(*args))


def run(seed, width, height):
    name = input(t("enter_name")).strip() or t("default_name")
    story = input(t("enter_backstory")).strip()
    game = Game(seed, width, height, name, story)
    start = time.time()
    p = game.player
    print(name, story, sep="\n")
    print(t("seed_label"), seed, t("size_label"), width, "×", height)
    print(t("intro2"), t("intro4"), t("help"), t("item_help"), sep="\n")
    while p.hp:
        print(header(game))
        key = keypress()
        if key == "q":
            return "q"
        if key == "?":
            print(t("help"), t("item_help"), sep="\n")
            continue
        if key == "c":
            print(t("stats").format(p))
            print(label(p.weapon))
            while p.points and p.allocate(input(t("points").format(p.points))):
                print(t("stats").format(p))
            continue
        arg = None
        if key in ("f", "h"):
            print(t("direction"))
            arg = keypress()
        elif key in ("x", "e", "u"):
            inventory(p)
            if not p.inventory:
                continue
            try:
                arg = int(input(t("choose"))) - 1
            except ValueError:
                continue
        game.act(key, arg)
        render(game)
    print(header(game))
    print(t("end").format(name, t(game.cause), p.kills, sum(i.key == "gold_coins" for i in p.inventory),
                          format_game_time(start), seed))
    return input(t("again")).strip().lower()


def main():
    try:
        choose_language()
        while True:
            seed, width, height = menu_get_seed()
            while True:
                choice = run(seed or str(random.randrange(1 << 63)), width, height)
                if choice == "q":
                    return
                if choice != "1":
                    break
    except (KeyboardInterrupt, EOFError):
        print(t("kb_exit"))
