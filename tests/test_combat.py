import unittest
from unittest.mock import Mock

from blind_roguelike.combat import strike
from blind_roguelike.effects import apply
from blind_roguelike.enemies import Enemy
from blind_roguelike.game import Game
from blind_roguelike.items import Item


def rolls(*values):
    rng = Mock()
    rng.random.side_effect = values
    rng.randint.return_value = 0
    return rng


class Combat(unittest.TestCase):
    def setUp(self):
        self.g = Game("sparring")
        self.p = self.g.player
        self.g.enemies.clear()

    def test_damage(self):
        for params, expected in [({}, 8), ({"heavy": True}, 12), ({"guard": True}, 4)]:
            self.assertEqual(strike(rolls(.5, .5, .5), 10, 5, 2, .1, **params), ("hit", expected))
        self.assertEqual(strike(rolls(.5, .5, .049), 10, 5, 2, .1), ("critical", 16))
        self.assertEqual(strike(rolls(.5, .5, .5), 1, 5, 9, .1), ("hit", 1))

    def test_avoidance(self):
        self.assertEqual(strike(rolls(.99), 10, 5, 2, .1), ("miss", 0))
        self.assertEqual(strike(rolls(.8), 10, 5, 2, .1, heavy=True), ("miss", 0))
        self.assertEqual(strike(rolls(.1, .01), 10, 5, 2, .1), ("dodge", 0))

    def test_death(self):
        self.p.pos = (5, 5)
        self.g.walls.clear()
        self.g.enemies = [Enemy((5, 4), "goblin")]
        self.p.hp = 1
        self.g.rng = rolls(.2, .5, .5)
        self.g.act("r")
        self.assertEqual((self.p.hp, self.g.cause), (0, "wounds"))
        self.assertFalse(self.g.act("r"))

    def test_refresh_and_death(self):
        self.p.hp = 4
        apply(self.p, "poison", "bat")
        self.g.act("r")
        apply(self.p, "poison", "bat")
        self.assertEqual(self.p.effects["poison"].remaining, 5)
        self.g.act("r")
        self.assertEqual((self.p.hp, self.g.cause), (0, "poison"))

    def test_potions(self):
        self.p.hp = 50
        self.p.stamina = 3
        self.p.inventory = [Item(k, True) for k in ("antidote", "energy", "potion_large")]
        apply(self.p, "poison", "bat")
        for _ in range(3):
            self.assertTrue(self.g.act("u", 0))
        self.assertEqual((self.p.hp, self.p.stamina), (100, 43))
        self.assertFalse(self.p.effects)

    def test_slots(self):
        self.p.inventory = [Item(k, True) for k in ("weapon", "axe", "iron", "boots_speed")]
        for i in range(4):
            self.g.act("e", i)
        self.assertEqual((self.p.weapon.value, self.p.defense, self.p.agility), (13, 8, 7))
        self.g.act("e", 1)
        self.assertEqual(self.p.weapon.value, 2)

    def test_wall_and_exhaustion(self):
        self.p.pos = (1, 1)
        self.g.act("a")
        self.assertEqual(self.p.pos, (1, 1))
        self.p.stamina = 4
        self.assertFalse(self.g.act("f", "a"))
        self.assertEqual((self.g.turn, self.p.stamina), (1, 4))

    def test_slow_turns(self):
        self.p.pos = (3, 3)
        self.g.walls.clear()
        e = Enemy((3, 6), "slime")
        self.g.enemies.append(e)
        self.g.act("f", "s")
        self.assertEqual(e.pos, (3, 5))
        self.g.act("f", "s")
        self.assertEqual(e.pos, (3, 5))

    def test_guard_expires(self):
        self.p.pos = (3, 3)
        self.g.walls.clear()
        self.g.enemies = [Enemy((3, 4), "goblin")]
        self.g.rng = rolls(*([.5] * 8))
        self.g.act("b")
        self.assertEqual(self.p.hp, 97)
        self.g.act("i")
        self.assertEqual(self.p.hp, 91)
