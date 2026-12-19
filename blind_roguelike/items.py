from dataclasses import dataclass
from .config import COST, GEAR, POTIONS


@dataclass(eq=False)
class Item:
    key: str
    known: bool = False

    def __post_init__(self):
        self.key = {"weapon": "club", "armor": "cloth"}.get(self.key, self.key)
        self.known |= self.key not in GEAR and self.key not in POTIONS
        self.slot, self.value, self.description, self.rarity, self.accuracy = GEAR.get(
            self.key, (None, POTIONS.get(self.key, 0), "glass", 1, 0))
        self.cost = COST if self.slot == "weapon" else 0


def manage(game, command, index):
    p = game.player
    if not isinstance(index, int) or not 0 <= index < len(p.inventory):
        game.log("invalid")
        return False
    item = p.inventory[index]
    if command == "x" and not item.known:
        item.known = True
        game.log("identified", item)
    elif command == "e" and item.known and item.slot:
        if p.gear.get(item.slot) is item:
            del p.gear[item.slot]
            game.log("removed", item)
        else:
            p.gear[item.slot] = item
            game.log("equipped", item)
    elif command == "u" and item.known and item.key in POTIONS:
        if item.key == "energy":
            p.recover(item.value)
        elif item.key == "antidote":
            p.effects.pop("poison", None)
        else:
            p.hp = min(p.max_hp, p.hp + item.value)
        p.inventory.remove(item)
        game.log("used", item)
    else:
        game.log("invalid" if item.known else "inspect_first")
        return False
    return True
