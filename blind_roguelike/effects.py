from dataclasses import dataclass
from .config import EFFECTS


@dataclass
class Effect:
    source: str
    remaining: int


def apply(player, key, source):
    # Reapplication refreshes duration without stacking.
    player.effects[key] = Effect(source, EFFECTS[key][0])


def tick(game):
    p = game.player
    for key, effect in list(p.effects.items()):
        damage = EFFECTS[key][1]
        if damage:
            game.log("tick", key, damage)
            p.hurt(damage)
        effect.remaining -= 1
        if not effect.remaining:
            del p.effects[key]
            game.log("expired", key)
        if not p.hp:
            game.cause = key
            break
