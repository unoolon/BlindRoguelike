import hashlib
import random
from collections import deque

from . import config as cfg
from .enemies import adjacent, DELTAS, distance


def gen_walls(rng, width=cfg.WIDTH, height=cfg.HEIGHT):
    return {(x, y) for y in range(height) for x in range(width)
            if x in (0, width - 1) or y in (0, height - 1)
            or rng.random() < cfg.WALL_DENSITY}


def reachable(start, walls, width, height, pit=None):
    """BFS in stable order. Entering the pit ends exploration."""
    queue = deque([start])
    depths = {start: 0}
    while queue:
        pos = queue.popleft()
        if pos == pit:
            continue
        for key in DELTAS:
            nxt = adjacent(pos, key)
            if (0 <= nxt[0] < width and 0 <= nxt[1] < height
                    and nxt not in walls and nxt not in depths):
                depths[nxt] = depths[pos] + 1
                queue.append(nxt)
    return depths


def derive_seed(base_seed_str, tag):
    """Создаёт детерминированное целочисленное зерно из строки seed и тега."""
    s = f"{base_seed_str}::{tag}".encode('utf-8')
    h = hashlib.sha256(s).digest()
    return int.from_bytes(h[:8], 'big', signed=False)


def stream(seed, floor, tag):
    return random.Random(derive_seed(seed, tag + (str(floor) if floor > 1 else "")))


def generate(seed, floor, width, height):
    if not (10 <= width <= 120 and 8 <= height <= 60):
        raise ValueError((width, height))
    depth = min(floor - 1, cfg.DEPTH_CAP)
    walls = gen_walls(stream(seed, floor, 'walls'), width, height)
    rng = stream(seed, floor, 'world')
    x, y = start = (rng.randrange(3, width - 3), rng.randrange(3, height - 3))
    # Even a solid floor now has 25 connected cells for at most 13 placements.
    walls.difference_update((i, j) for i in range(x - 2, x + 3) for j in range(y - 2, y + 3))
    depths = reachable(start, walls, width, height)
    farthest = max(depths.values())
    pit = stream(seed, floor, 'pits').choice([p for p, d in depths.items() if d == farthest])
    cells = [p for p in depths if p not in (start, pit)]
    rng = stream(seed, floor, 'enemies')
    spawns = rng.sample([p for p in cells if distance(p, start) > cfg.SAFE_DISTANCE], cfg.ENEMIES)
    weights = [1 + cfg.STRONG_WEIGHT * depth if k == 'skeleton' else 1 for k in cfg.MONSTERS]
    monsters = list(zip(spawns, rng.choices(list(cfg.MONSTERS), weights, k=cfg.ENEMIES)))
    cells = [p for p in cells if p not in spawns]
    rng = stream(seed, floor, 'items')
    rng.shuffle(cells)
    items = {cells.pop(): ['compass']}
    for slot in ('armor', 'weapon'):
        keys = [k for k, v in cfg.GEAR.items() if v[0] == slot and v[3]]
        weights = [cfg.RARITY_WEIGHTS[cfg.GEAR[k][3] - 1] +
                   (cfg.RARE_GROWTH * depth if cfg.GEAR[k][3] >= 3 else 0) for k in keys]
        items[cells.pop()] = rng.choices(keys, weights)
    rng = stream(seed, floor, 'chests')
    loot = [*cfg.POTIONS, 'gold_coins', 'ring_strength', 'boots_speed', 'tree_seed']
    chests = {}
    for _ in range(rng.randint(1, cfg.MAX_CHESTS)):
        chests[cells.pop()] = rng.choices(loot, k=rng.randint(1, cfg.MAX_LOOT))
    return walls, start, monsters, items, pit, chests
