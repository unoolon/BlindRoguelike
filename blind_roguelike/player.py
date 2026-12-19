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
    strength: int = cfg.ATTRIBUTE
    agility: int = cfg.ATTRIBUTE
    perception: int = cfg.ATTRIBUTE
    defense: int = 0
    level: int = 1
    xp: int = 0
    kills: int = 0
    inventory: list = field(default_factory=list)
    effects: dict = field(default_factory=dict)

    def hurt(self, amount):
        self.hp = max(0, self.hp - amount)

    def recover(self, amount):
        self.stamina = min(cfg.STAMINA, self.stamina + amount)
