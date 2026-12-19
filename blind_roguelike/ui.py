import os
import random
from . import config as cfg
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

def get_key():
    if not sys.stdin.isatty():
        return input().strip().lower()
    if os.name == "nt":
        import msvcrt
        key = msvcrt.getwch()
        if key in ("\xe0", "\x00"):
            return {"H": "w", "P": "s", "K": "a", "M": "d"}.get(msvcrt.getwch(), "")
        return key.lower()

    import select
    import termios
    import tty
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd, termios.TCSANOW)
        key = os.read(fd, 1)
        if key == b"\x1b":
            seq = b""
            while len(seq) < 8 and select.select([fd], [], [], .06)[0]:
                seq += os.read(fd, 1)
                if len(seq) >= 2 and seq[-1:] >= b"@":
                    break
            if seq[:1] in (b"[", b"O"):
                return {b"A": "w", b"B": "s", b"C": "d", b"D": "a"}.get(seq[1:], "")
            return ""
        if key in (b"", b"\x04"):
            raise EOFError
        while key[0] >= 128 and len(key) < 4 and select.select([fd], [], [], .04)[0]:
            key += os.read(fd, 1)
            if key.decode("utf-8", "ignore"):
                break
        return key.decode("utf-8", "ignore").lower()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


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
            print(t("found_compass") if args[0].key == "compass"
                  else t("inv_added").format(item=label(*args)))
        else:
            print(t(key).format(*args))


def help_text():
    print(t("help"), t("item_help"), t("costs").format(cfg.COST, cfg.HEAVY_COST, cfg.REST), sep="\n")


def run(seed, width, height):
    name = input(t("enter_name")).strip() or t("default_name")
    story = input(t("enter_backstory")).strip()
    game = Game(seed, width, height, name, story)
    start = time.time()
    p = game.player
    print(name, story, sep="\n")
    print(t("seed_label"), seed, t("size_label"), width, "×", height)
    print("BLIND ROGUELIKE", t("intro2"), t("intro4"), sep="\n")
    help_text()
    while p.hp:
        print(header(game))
        key = keypress()
        if key == "q":
            return "q"
        if key == "?":
            help_text()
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
