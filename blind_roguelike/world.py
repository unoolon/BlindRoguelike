import random, hashlib
from .config import WIDTH, HEIGHT, WALL_DENSITY
# Генерация стен
def gen_walls(rng, WIDTH=WIDTH, HEIGHT=HEIGHT):
    walls = set()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if rng.random() < WALL_DENSITY:
                walls.add((x, y))
    # Делаем границу непроходимой
    for x in range(WIDTH):
        walls.add((x, 0))
        walls.add((x, HEIGHT - 1))
    for y in range(HEIGHT):
        walls.add((0, y))
        walls.add((WIDTH - 1, y))
    # Гарантируем проходимую рамку входа/старта
    for x in range(3):
        walls.discard((x, 0))
        walls.discard((x, 1))
    return walls

# Поиск свободной клетки
def random_free_cell(walls, forbidden, rng, WIDTH, HEIGHT):
    if rng is None:
        rng = random
    while True:
        p = (rng.randrange(WIDTH), rng.randrange(HEIGHT))
        if p not in walls and p not in forbidden:
            return p

def derive_seed(base_seed_str, tag):
    """Создаёт детерминированное целочисленное зерно из строки seed и тега."""
    s = f"{base_seed_str}::{tag}".encode('utf-8')
    h = hashlib.sha256(s).digest()
    return int.from_bytes(h[:8], 'big', signed=False)


def stream(seed, floor, tag):
    return random.Random(derive_seed(seed, tag + (str(floor) if floor > 1 else "")))


def generate(seed, floor, width, height):
    from .config import ENEMIES
    walls = gen_walls(stream(seed, floor, 'walls'), width, height)
    taken = set()

    def place(rng):
        pos = random_free_cell(walls, taken, rng, width, height)
        taken.add(pos)
        return pos

    start = place(stream(seed, floor, 'world'))
    rng = stream(seed, floor, 'enemies')
    monsters = [(place(rng), rng.choice(['goblin', 'slime', 'bat', 'skeleton']))
                for _ in range(ENEMIES)]
    rng = stream(seed, floor, 'items')
    items = {place(rng): ['compass']}
    for choices in [('cloth', 'leather', 'mail', 'iron'), ('club', 'dagger', 'sword', 'axe')]:
        items[place(rng)] = [rng.choice(choices)]
    pit = place(stream(seed, floor, 'pits'))
    rng = stream(seed, floor, 'chests')
    loot = ['energy', 'antidote', 'potion_small', 'potion_large', 'gold_coins', 'ring_strength', 'boots_speed', 'tree_seed']
    chests = {}
    for _ in range(rng.randrange(1, 4)):
        pos = place(rng)
        chests[pos] = [rng.choice(loot) for _ in range(rng.randint(1, 2))]
    return walls, start, monsters, items, pit, chests
