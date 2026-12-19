import unittest
from blind_roguelike.game import Game
from blind_roguelike.enemies import Enemy


class Turns(unittest.TestCase):
    def setUp(self):
        self.g = Game("test")
        self.p = self.g.player
        self.p.pos = (3, 3)
        self.g.enemies = []

    def test_costs(self):
        g = self.g
        for key in ("?", "c", "f", "!", "p"):
            self.assertFalse(g.act(key))
        g.act("h", "w")
        self.assertEqual((g.turn, self.p.stamina), (1, 85))
        g.act("r")
        self.assertEqual(self.p.stamina, 100)

    def test_collision(self):
        self.g.enemies = [Enemy((3, 2), "goblin")]
        self.g.act("w")
        self.assertEqual(self.p.pos, (3, 3))
        self.assertEqual(self.p.stamina, 95)
        self.assertGreater(self.p.hp, 0)
        self.assertEqual(sum(k.startswith("incoming") for k, _ in self.g.events), 1)

    def test_effect(self):
        from blind_roguelike.effects import apply
        apply(self.p, "bleed", "goblin")
        for _ in range(3):
            self.g.act("i")
        self.assertEqual(self.p.hp, 94)
        self.assertFalse(self.p.effects)
