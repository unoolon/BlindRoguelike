TEXT = {
    'ru': {
        'lang_prompt': "Выберите язык / Select language:\n1) Английский\n2) Русский\nВаш выбор [1-2]: ",
        'menu_title': "=== Меню ===",
        'menu_start': "1) Начать игру",
        'menu_set_seed': "2) Установить seed мира (текущий: {shown_seed})",
        'menu_set_size': "3) Установить размер мира (текущий: {w} x {h})",
        'menu_exit': "4) Выход",
        'menu_prompt': "Выберите пункт [1-4]: ",
        'seed_random': "случайный",
        'seed_enter': "Введите seed (пусто — случайный): ",
        'seed_reset': "Seed сброшен: будет случайный мир.\n",
        'seed_set': "Seed установлен: {seed}\n",
        'size_w': "Ширина (минимум 10, максимум 120): ",
        'size_h': "Высота  (минимум 8,  максимум 60): ",
        'size_unchanged': "Размер не изменён.\n",
        'size_set': "Размер мира установлен: {w} x {h}\n",
        'size_invalid': "Некорректное число. Размер не изменён.\n",
        'exit': "Выход.",
        'unknown_menu': "Неизвестный пункт.\n",
        'enter_name': "Введите имя персонажа (пусто — Безымянный): ",
        'default_name': "Безымянный",
        'enter_backstory': "Короткая предыстория героя (можно оставить пустым): ",
        'hero_label': "Герой",
        'backstory_label': "Предыстория",
        'backstory_dash': "—",
        'intro1': "Невидимый рогалик. Двигайтесь WASD (или стрелками). Q — выход.",
        'intro2': "Ничего не отображается, кроме лога. Координаты включатся после находки компаса.",
        'intro3': "На карте можно найти: компас, броню и оружие.",
        'intro4': "Иногда встречаются ямы: наступите, чтобы попасть на другую локацию.",
        'pit_found': "  | Событие: Вы провалились в яму и попали на другую локацию!",
        'level_label': "Локация",
        'char_level': "Уровень героя",
        'xp_label': "опыта",
        'level_up': "  | Событие: {name} повышает уровень до {level}!",
        'intro5': "Герой получает опыт и повышает уровни по ходу игры.",
        'intro6': "На карте могут быть сундуки с лутом.",
        'found_chest': "  | Событие: Вы нашли сундук.",
        'opened_chest': "  | Событие: Вы открыли сундук и нашли: {items}.",
        'floor_transition': "  | Событие: Вы перешли на новый этаж подземелья: {floor}",
        'loot_names': {
            'potion_small': 'малое зелье лечения',
            'potion_large': 'большое зелье лечения',
            'gold_coins': 'золотые монеты',
            'ring_strength': 'кольцо силы',
            'boots_speed': 'сапоги скорости',
            'tree_seed': 'семечко дерева',
        },
        'plant_help': "'P' — посадить семечко рядом (тратит ход).",
        'plant_success': "  | Событие: Вы посадили семечко, выросло дерево.",
        'plant_fail_no_seed': "  | Действие: Нет семечка в инвентаре.",
        'plant_fail_no_space': "  | Действие: Рядом нет свободной клетки для дерева.",
        'extra_action': "Доп.действие: 'K' — прислушаться; 'I' — инвентарь (оба тратят ход).\n",
        'inventory_title': "Инвентарь:",
        'inventory_empty': "(пусто)",
        'inventory_key': "'I' — открыть инвентарь",
        'item_names': {'compass': 'компас', 'armor': 'броня', 'weapon': 'оружие'},
        'inv_added': "  | В инвентарь добавлено: {item}",
        'inv_shown': "Вы открыли инвентарь: ",
        'seed_label': "Seed мира",
        'size_label': "Размер мира",
        'turn_header': "[Ход {turn}]",
        'seed_in_header': " | seed: {seed}",
        'collide_death': "  | Событие: Вас настиг враг. Игра окончена.",
        'press_key_quit': "Вы вышли из игры.",
        'listen_result_prefix': "Вы прислушались: ",
        'listen_silent': "Вы прислушались: вокруг тихо.",
        'dir_n': "на севере",
        'dir_s': "на юге",
        'dir_e': "на востоке",
        'dir_w': "на западе",
        'dir_ne': "на северо-востоке",
        'dir_nw': "на северо-западе",
        'dir_se': "на юго-востоке",
        'dir_sw': "на юго-западе",
        'dir_near': "рядом",
        'nearest_in': ". Ближайший в {dist} кл.",
        'found_compass': "  | Событие: Вы нашли компас! Теперь координаты видны.",
        'found_armor': "  | Событие: Вы нашли броню. Вы чувствуете себя защищённее.",
        'found_weapon': "  | Событие: Вы нашли оружие. Оно внушает уверенность.",
        'moved_with_coords': "  -> Игрок переместился в {x},{y}",
        'moved_no_coords': "  -> Игрок переместился.",
        'bump_wall': "  | Событие: Стена. Движение отменено.",
        'unknown_action': "  | Действие: Пропуск/неизвестная команда.",
        'killed_at': "[Ход {turn}] Событие: {enemy} убил героя {name} на координатах {x},{y}. Игра окончена.",
        'killed': "[Ход {turn}] Событие: {enemy} убил героя {name}. Игра окончена.",
        'kb_exit': "\nВыход.",
        'time_label': "Время",
        'time_format': "{minutes:02d}:{seconds:02d}",
        'enemy_names': {'goblin': 'гоблин', 'slime': 'слизь', 'bat': 'летучая мышь', 'skeleton': 'скелет'},
    },
    'en': {
        'lang_prompt': "Select language / Выберите язык:\n1) English\n2) Русский\nYour choice [1-2]: ",
        'menu_title': "=== Menu ===",
        'menu_start': "1) Start game",
        'menu_set_seed': "2) Set world seed (current: {shown_seed})",
        'menu_set_size': "3) Set world size (current: {w} x {h})",
        'menu_exit': "4) Exit",
        'menu_prompt': "Choose [1-4]: ",
        'seed_random': "random",
        'seed_enter': "Enter seed (empty — random): ",
        'seed_reset': "Seed reset: world will be random.\n",
        'seed_set': "Seed set: {seed}\n",
        'size_w': "Width (min 10, max 120): ",
        'size_h': "Height (min 8, max 60): ",
        'size_unchanged': "Size unchanged.\n",
        'size_set': "World size set: {w} x {h}\n",
        'size_invalid': "Invalid number. Size unchanged.\n",
        'exit': "Exit.",
        'unknown_menu': "Unknown option.\n",
        'enter_name': "Enter character name (empty — Nameless): ",
        'default_name': "Nameless",
        'enter_backstory': "Short backstory (can be empty): ",
        'hero_label': "Hero",
        'backstory_label': "Backstory",
        'backstory_dash': "—",
        'intro1': "Invisible roguelike. Move with WASD (or arrows). Q — quit.",
        'intro2': "Nothing is displayed except the log. Coordinates appear after finding a compass.",
        'intro3': "You can find on the map: compass, armor and weapon.",
        'intro4': "Sometimes there are pits: step onto one to reach another area.",
        'pit_found': "  | Event: You fell into a pit and reached another location!",
        'level_label': "Level",
        'char_level': "Hero level",
        'xp_label': "XP",
        'level_up': "  | Event: {name} levels up to {level}!",
        'intro5': "The hero gains XP and levels up during the game.",
        'intro6': "There may be chests with loot on the map.",
        'found_chest': "  | Event: You found a chest.",
        'opened_chest': "  | Event: You opened the chest and found: {items}.",
        'floor_transition': "  | Event: You moved to a new dungeon floor: {floor}",
        'loot_names': {
            'potion_small': 'small healing potion',
            'potion_large': 'large healing potion',
            'gold_coins': 'gold coins',
            'ring_strength': 'ring of strength',
            'boots_speed': 'boots of speed',
            'tree_seed': 'tree seed',
        },
        'plant_help': "'P' — plant a seed nearby (costs a turn).",
        'plant_success': "  | Event: You planted a seed and a tree grew.",
        'plant_fail_no_seed': "  | Action: No seed in inventory.",
        'plant_fail_no_space': "  | Action: No free adjacent cell to plant a tree.",
        'extra_action': "Extra actions: 'K' — listen; 'I' — inventory (both cost a turn).\n",
        'inventory_title': "Inventory:",
        'inventory_empty': "(empty)",
        'inventory_key': "'I' — open inventory",
        'item_names': {'compass': 'compass', 'armor': 'armor', 'weapon': 'weapon'},
        'inv_added': "  | Added to inventory: {item}",
        'inv_shown': "You opened your inventory: ",
        'seed_label': "World seed",
        'size_label': "World size",
        'turn_header': "[Turn {turn}]",
        'seed_in_header': " | seed: {seed}",
        'collide_death': "  | Event: An enemy caught you. Game over.",
        'press_key_quit': "You quit the game.",
        'listen_result_prefix': "You listened: ",
        'listen_silent': "You listened: it is quiet around.",
        'dir_n': "to the north",
        'dir_s': "to the south",
        'dir_e': "to the east",
        'dir_w': "to the west",
        'dir_ne': "to the northeast",
        'dir_nw': "to the northwest",
        'dir_se': "to the southeast",
        'dir_sw': "to the southwest",
        'dir_near': "nearby",
        'nearest_in': ". Nearest at {dist} tiles.",
        'found_compass': "  | Event: You found a compass! Coordinates are now visible.",
        'found_armor': "  | Event: You found armor. You feel safer.",
        'found_weapon': "  | Event: You found a weapon. It inspires confidence.",
        'moved_with_coords': "  -> Player moved to {x},{y}",
        'moved_no_coords': "  -> Player moved.",
        'bump_wall': "  | Event: Wall. Movement cancelled.",
        'unknown_action': "  | Action: Skip/unknown command.",
        'killed_at': "[Turn {turn}] Event: {enemy} killed the hero {name} at {x},{y}. Game over.",
        'killed': "[Turn {turn}] Event: {enemy} killed the hero {name}. Game over.",
        'kb_exit': "\nExit.",
        'time_label': "Time",
        'time_format': "{minutes:02d}:{seconds:02d}",
        'enemy_names': {'goblin': 'goblin', 'slime': 'slime', 'bat': 'bat', 'skeleton': 'skeleton'},
    }
}


def add(key, ru, en):
    TEXT['ru'][key] = ru
    TEXT['en'][key] = en


add("stats", "HP {0.hp}/{0.max_hp} | Выносливость {0.stamina} | Сила {0.strength} | Ловкость {0.agility} | Восприятие {0.perception} | Защита {0.defense}",
    "HP {0.hp}/{0.max_hp} | Stamina {0.stamina} | Strength {0.strength} | Agility {0.agility} | Perception {0.perception} | Defense {0.defense}")
add("help", "WASD / стрелки — шаг или удар. F/H — удар / сильный удар, затем направление. B — блок, R — отдых, K — слух, I — вещи, P — дерево, C — герой, ? — помощь, Q — выход.", "WASD / arrows move or strike. F/H light / heavy strike, then direction. B guard, R rest, K listen, I inventory, P plant, C hero, ? help, Q quit.")
add("direction", "Куда ударить? WASD", "Which way? WASD")
add("invalid", "Действие отменено. ? — помощь.", "Cancelled. ? for help.")
add("level", "Уровень повышен до {}!", "Level {} reached!")
add("tired", "Не хватает сил. R — отдых.", "Too tired. R to rest.")
add("air", "Вы рассекаете воздух.", "You swing through empty air.")
add("miss", "Удар прошёл мимо.", "Your blow misses.")
add("dodge", "Цель ускользает.", "Something slips away.")
add("hit", "В ответ раздаётся вскрик.", "A cry of pain answers your blow.")
add("critical", "Точный удар! Слышен хруст.", "Critical hit! A sharp crack.")
add("fall", "Слышен звук падающего тела.", "A body hits the ground.")
add("guard", "Вы прикрываетесь.", "You brace for impact.")
add("rest", "Вы переводите дух.", "You catch your breath.")
add("incoming_miss", "Что-то свистит у виска.", "Something whistles past your ear.")
add("incoming_dodge", "Вы успеваете увернуться.", "You dodge in time.")
add("incoming_hit", "Что-то ранит вас. −{} HP.", "Something cuts you. −{} HP.")
add("incoming_critical", "Сокрушительный удар! −{} HP.", "A crushing blow! −{} HP.")
add("wounds", "боевые ранения", "combat wounds")
add("status", "Этаж {} / Ход {} / Уровень {} (опыт {}) / HP {}/{} / Выносливость {}", "Floor {} / Turn {} / Level {} (XP {}) / HP {}/{} / Stamina {}")
add("coords", "Координаты {},{}", "Coordinates {},{}")
add("end", "{} погибает. Причина — {}. Убийств {}. Монет {}. Время {}. Seed {}.", "{} died from {}. Kills {}. Coins {}. Time {}. Seed {}.")
add("again", "1 — новый забег, Enter — меню, Q — выход", "1 new run, Enter menu, Q quit")
add("bleed", "кровотечение", "bleeding")
add("poison", "отравление", "poisoning")
add("slow", "замедление", "slowing")
add("tick", "{} −{} HP", "{} −{} HP")
add("expired", "Прошло состояние «{}».", "Recovered from {}.")
add("afflicted", "Вы чувствуете недомогание — {}.", "You feel the onset of {}.")
add("sound_goblin", "Тяжёлые шаги, хриплое дыхание", "Heavy steps and ragged breathing")
add("sound_bat", "Писк и хлопанье крыльев", "Squeaks and fluttering wings")
add("sound_slime", "Влажное хлюпанье", "Wet squelching")
add("sound_skeleton", "Костяной стук", "Bones rattling")
add("glass", "Стеклянная бутылочка", "Small glass bottle")
add("metal", "Длинный металлический предмет", "Long metal object")
add("heavy", "Тяжёлый предмет из металла", "Heavy metal object")
add("soft", "Мягкий свёрток", "Soft bundle")
add("wood", "Гладкий кусок дерева", "Smooth length of wood")
add("round", "Небольшое кольцо", "Small ring")
add("bare", "Голые руки", "Bare hands")
add("fists", "кулаки", "fists")
add("club", "деревянная дубинка", "wooden club")
add("dagger", "ржавый кинжал", "rusty dagger")
add("sword", "короткий меч", "short sword")
add("axe", "боевой топор", "battle axe")
add("cloth", "тканевая одежда", "cloth clothing")
add("leather", "кожаная броня", "leather armor")
add("mail", "кольчуга", "chain mail")
add("iron", "железная броня", "iron armor")
add("energy", "зелье выносливости", "stamina potion")
add("antidote", "противоядие", "antidote")
add("identified", "На ощупь это {}.", "You recognize {} by touch.")
add("equipped", "Надето — {}.", "Equipped {}.")
add("removed", "Снято — {}.", "Removed {}.")
add("used", "Вы выпили {}.", "You drank {}.")
add("inspect_first", "Сначала исследуйте предмет (X).", "Examine it first (X).")
add("choose", "Введите номер предмета или Enter для отмены. ", "Item number or Enter to cancel. ")
add("weapon_info", "урон {}, точность {:+.0%}, выносливость {}", "damage {}, accuracy {:+.0%}, stamina {}")
add("armor_info", "защита +{}", "defense +{}")
add("ring_info", "сила +{}", "strength +{}")
add("boots_info", "ловкость +{}", "agility +{}")
add("energy_info", "выносливость +{}", "stamina +{}")
add("cure", "снимает отравление", "cures poisoning")
add("item_help", "X — исследовать, U — выпить, E — надеть или снять. * — надето.", "X examine, U drink, E equip or remove. * equipped.")
add("points", "Свободных очков {}. 1 сила, 2 ловкость, 3 восприятие, Enter назад. ", "Points {}. 1 strength, 2 agility, 3 perception, Enter back. ")
add("gain", "Получено опыта — {}.", "Gained {} XP.")
add("sources", "Различимых звуков — {}.", "Distinct sounds — {}.")
add("muffled", "Невнятный шорох", "A muffled rustle")
add("close", "совсем близко", "very close")
add("near", "неподалёку", "nearby")
add("far", "вдалеке", "far away")
add("unclear", "где-то вокруг", "somewhere around you")
add("touch_tree", "Ладонь царапает грубая кора.", "Rough bark scratches your palm.")
add("bump_wall", "Пальцы касаются холодного камня.", "Your fingers brush cold stone.")
add("rough", "Под рукой неровная стена.", "Your hand meets an uneven wall.")
add("found_chest", "Вы нащупываете деревянный сундук и поднимаете крышку.", "You feel a wooden chest and lift its lid.")
add("step1", "Под ногами влажная земля.", "Damp earth gives underfoot.")
add("step2", "Под подошвой что-то хрустит.", "Something crunches underfoot.")
add("step3", "Вы осторожно делаете шаг.", "You take a careful step.")
add("warning", "Совсем рядом слышно дыхание.", "You hear breathing close by.")
add("warning2", "Рядом что-то шевельнулось.", "Something stirs close by.")
