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

    def test_items(self):
        from blind_roguelike.items import Item
        self.p.inventory = [Item("ring_strength"), Item("potion_small", True)]
        self.assertFalse(self.g.act("e", 0))
        self.g.act("x", 0)
        for strength in (8, 5, 8):
            self.g.act("e", 0)
            self.assertEqual(self.p.strength, strength)
        self.p.hp = 20
        self.g.act("u", 1)
        self.assertEqual(self.p.hp, 45)
        self.assertFalse(self.g.act("u", 1))

    def test_kill(self):
        e = Enemy((3, 2), "goblin")
        e.hp = 1
        self.g.enemies.append(e)
        self.g.rng.seed(1)
        self.g.act("w")
        self.assertFalse(self.g.enemies)
        self.g.act("f", "w")
        self.assertEqual((self.p.level, self.p.xp, self.p.kills), (2, 5, 1))
        self.assertEqual((self.p.hp, self.p.max_hp), (110, 110))
        self.assertTrue(self.p.allocate("3"))
        self.assertFalse(self.p.allocate("2"))
        self.assertEqual(self.p.perception, 6)

    def test_listen(self):
        self.g.enemies = [Enemy((3, 2), "slime", skip=True)]
        self.g.act("k")
        self.assertIn(("heard", ("sound_slime", "dir_n", "close")), self.g.events)

    def test_world(self):
        from blind_roguelike.world import reachable
        for w, h in ((10, 8), (120, 60)):
            for seed in range(10):
                g = Game(seed, w, h)
                cells = reachable(g.player.pos, g.walls, w, h, g.pit)
                placed = [g.pit, g.player.pos, *g.items, *g.chests, *(e.pos for e in g.enemies)]
                self.assertEqual(len(placed), len(set(placed)))
                self.assertTrue(set(placed) <= cells.keys())
