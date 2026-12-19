from .items import Item
from dataclasses import dataclass, field
from . import config as cfg


@dataclass
class Player:
    name: str
    backstory: str = ""
    pos: tuple = (0, 0)
    hp: int = cfg.HEALTH
    max_hp: int = cfg.HEALTH
    stamina: int = cfg.STAMINA
    base_strength: int = cfg.ATTRIBUTE
    base_agility: int = cfg.ATTRIBUTE
    perception: int = cfg.ATTRIBUTE
    base_defense: int = 0
    level: int = 1
    xp: int = 0
    kills: int = 0
    points: int = 0
    inventory: list = field(default_factory=list)
    effects: dict = field(default_factory=dict)

    def hurt(self, amount):
        self.hp = max(0, self.hp - amount)

    def recover(self, amount):
        self.stamina = min(cfg.STAMINA, self.stamina + amount)

    gear: dict = field(default_factory=dict)

    def find(self, key):
        return next((i for i in self.inventory if i.key == key), None)

    @property
    def weapon(self):
        return self.gear.get("weapon") or Item("fists", True)

    @property
    def strength(self):
        return self.base_strength + (self.gear["ring"].value if "ring" in self.gear else 0)

    @property
    def agility(self):
        return self.base_agility + (self.gear["boots"].value if "boots" in self.gear else 0)

    @property
    def defense(self):
        return self.base_defense + (self.gear["armor"].value if "armor" in self.gear else 0)

    def allocate(self, choice):
        attributes = {"1": "base_strength", "2": "base_agility", "3": "perception"}
        if self.points and choice in attributes:
            attr = attributes[choice]
            setattr(self, attr, getattr(self, attr) + 1)
            self.points -= 1
            return True
        return False
