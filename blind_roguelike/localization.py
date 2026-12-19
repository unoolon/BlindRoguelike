TEXT = {
    'ru': {
        'lang_prompt': "Выберите язык / Select language:\n1) English\n2) Русский\nВыбор / Choice [1-2]: ",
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
        'loot_names': {
            'potion_small': 'малое зелье лечения',
            'potion_large': 'большое зелье лечения',
            'gold_coins': 'золотые монеты',
            'ring_strength': 'кольцо силы',
            'boots_speed': 'сапоги скорости',
            'tree_seed': 'семечко дерева',
        },
        'inventory_title': "Инвентарь:",
        'inventory_empty': "(пусто)",
        'item_names': {'compass': 'компас', 'armor': 'броня', 'weapon': 'оружие'},
        'seed_label': "Seed мира",
        'size_label': "Размер мира",
        'listen_silent': "Вы прислушались: вокруг тихо.",
        'dir_n': "на севере",
        'dir_s': "на юге",
        'dir_e': "на востоке",
        'dir_w': "на западе",
        'dir_ne': "на северо-востоке",
        'dir_nw': "на северо-западе",
        'dir_se': "на юго-востоке",
        'dir_sw': "на юго-западе",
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
        'loot_names': {
            'potion_small': 'small healing potion',
            'potion_large': 'large healing potion',
            'gold_coins': 'gold coins',
            'ring_strength': 'ring of strength',
            'boots_speed': 'boots of speed',
            'tree_seed': 'tree seed',
        },
        'inventory_title': "Inventory:",
        'inventory_empty': "(empty)",
        'item_names': {'compass': 'compass', 'armor': 'armor', 'weapon': 'weapon'},
        'seed_label': "World seed",
        'size_label': "World size",
        'listen_silent': "You listened: it is quiet around.",
        'dir_n': "to the north",
        'dir_s': "to the south",
        'dir_e': "to the east",
        'dir_w': "to the west",
        'dir_ne': "to the northeast",
        'dir_nw': "to the northwest",
        'dir_se': "to the southeast",
        'dir_sw': "to the southwest",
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
add("intro2", "В темноте остаются слух и осязание. Компас откроет ваши координаты.", "In darkness, rely on sound and touch. A compass reveals your coordinates.")
add("intro4", "Прислушайтесь к сквозняку. Яма ведёт на следующий этаж.", "Listen for a draft. A pit leads down to the next floor.")
add("draft", "Откуда-то тянет холодом", "A cold draft brushes your skin")
add("inv_added", "Находка — {item}", "Found {item}")
add("pit_found", "Земля уходит из-под ног. Вы падаете на следующий этаж.", "The ground gives way. You fall to the next floor.")
add("plant_success", "Семечко прорастает. Рядом шелестят листья.", "The seed sprouts. Leaves rustle beside you.")
add("plant_fail_no_seed", "Нет семечка.", "You have no seed.")
add("plant_fail_no_space", "Здесь негде посадить дерево.", "There is no safe spot to plant here.")
add("found_compass", "Вы узнаёте компас. Теперь доступны координаты.", "You recognize a compass. Coordinates are now available.")
add("costs", "Удар −{} сил, сильный −{}, отдых +{}. Блок вдвое снижает физический урон. I и K тратят ход.", "Strike −{} stamina, heavy −{}, rest +{}. Guard halves physical damage. I and K take a turn.")
