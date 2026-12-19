import random, hashlib
from .config import WIDTH, HEIGHT, WALL_DENSITY
# Генерация стен
def gen_walls(rng):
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
def random_free_cell(walls, forbidden=set(), rng=None):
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
