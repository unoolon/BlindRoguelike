from . import config as cfg
from .config import MONSTERS
from dataclasses import dataclass

DELTAS = dict(w=(0, -1), s=(0, 1), a=(-1, 0), d=(1, 0))


def adjacent(pos, key):
    dx, dy = DELTAS[key]
    return pos[0] + dx, pos[1] + dy


def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


@dataclass
class Enemy:
    pos: tuple
    kind: str
    skip: bool = False
    floor: int = 1
 
    def __post_init__(self):
        self.hp, self.power, self.defense, self.xp, self.dodge, self.effect = MONSTERS[self.kind]
        depth = min(self.floor - 1, cfg.DEPTH_CAP)
        self.hp = round(self.hp * (1 + depth * cfg.HP_GROWTH))
        self.power = round(self.power * (1 + depth * cfg.POWER_GROWTH))

    def step(self, game):
        if self.kind in ('slime', 'skeleton'):
            self.skip = not self.skip
            if not self.skip:
                return self.pos
        options = [adjacent(self.pos, k) for k in DELTAS]
        options = [p for p in options if game.free(p)] + [self.pos]
        game.moves.shuffle(options)
        alerted = self.kind == 'slime' and distance(self.pos, game.player.pos) <= game.noise
        if alerted or self.kind in ('goblin', 'skeleton'):
            return min(options, key=lambda p: distance(p, game.player.pos))
        return options[0]
