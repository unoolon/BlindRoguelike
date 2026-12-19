import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from blind_roguelike import config, ui
from blind_roguelike.enemies import DELTAS, adjacent
from blind_roguelike.game import Game
from blind_roguelike.items import Item
from blind_roguelike.world import reachable


class Runs(unittest.TestCase):
    def test_plant(self):
        game = Game("seed")
        game.player.inventory.append(Item("tree_seed"))
        self.assertTrue(game.act("p"))
        self.assertEqual(len(game.trees), 1)
        self.assertFalse(game.player.inventory)
        self.assertFalse(game.free(next(iter(game.trees))))
        self.assertIn(game.pit, reachable(game.player.pos, game.walls | game.trees,
                                          game.width, game.height))

    def test_compass_and_chest(self):
        game = Game("secret")
        p = game.player
        game.enemies.clear()
        x, y = p.pos
        game.chests[x + 1, y] = ["potion_large"]
        game.items[x + 2, y] = ["compass"]
        game.act("d")
        out = StringIO()
        with redirect_stdout(out):
            ui.render(game)
        self.assertNotIn(ui.t("loot_names")["potion_large"], out.getvalue())
        self.assertIn(ui.t("glass"), out.getvalue())
        self.assertNotIn(f"{x+1},{y}", ui.header(game))
        game.chests.pop((x + 2, y), None)
        game.act("d")
        self.assertIn(f"{x+2},{y}", ui.header(game))

    def test_languages(self):
        self.assertEqual(ui.TEXT["ru"].keys(), ui.TEXT["en"].keys())
        for lang in ("ru", "en"):
            with patch.object(ui, "LANG", lang):
                for key in (*config.GEAR, *config.POTIONS):
                    self.assertTrue(ui.label(Item(key, True)))
                for key in config.MONSTERS:
                    self.assertNotIn(ui.t("enemy_names")[key], ui.t("sound_" + key))

    def test_seed_replay(self):
        a, b = Game("replay"), Game("replay")
        self.assertEqual(a.walls, b.walls)
        self.assertEqual(a.chests, b.chests)
        self.assertEqual(a.items, b.items)
        for key in "krbhfirk" * 20:
            for game in (a, b):
                game.act(key, "s")
                positions = {e.pos for e in game.enemies}
                self.assertEqual(len(positions), len(game.enemies))
                self.assertFalse(positions & (game.walls | {game.player.pos}))
            self.assertEqual((a.events, a.enemies, a.player), (b.events, b.enemies, b.player))
            if not a.player.hp:
                break

    def test_floor_sequence(self):
        game = Game("descent", 10, 8)
        for floor in range(2, 6):
            game.enemies.clear()  # Isolate movement and floor transitions.
            depths = reachable(game.pit, game.walls, game.width, game.height)
            while game.floor < floor:
                pos = game.player.pos
                key = next(k for k in DELTAS if depths.get(adjacent(pos, k)) == depths[pos] - 1)
                game.act(key)
            self.assertEqual(game.floor, floor)
            self.assertGreaterEqual(game.player.level, floor)

    def test_terminal_death_and_restart(self):
        for lang, summary in (("en", "Kills"), ("ru", "Убийств")):
            out = StringIO()
            with patch.object(ui, "LANG", lang), redirect_stdout(out), \
                    patch("builtins.input", side_effect=["Ada", "story", "1"]), \
                    patch.object(ui, "keypress", side_effect=["r"] * 400):
                self.assertEqual(ui.run("test", 10, 8), "1")
            self.assertIn(summary, out.getvalue())
            self.assertNotIn(ui.t("coords").split()[0], out.getvalue().splitlines()[-1])

    def test_bottleneck(self):
        game = Game("blocked", 10, 8)
        game.player.pos = (1, 1)
        game.pit = (3, 1)
        game.items.clear()
        game.chests.clear()
        game.enemies.clear()
        game.walls = {(x, y) for x in range(10) for y in range(8)
                      if (x, y) not in {(1, 1), (2, 1), (3, 1)}}
        game.player.inventory.append(Item("tree_seed"))
        self.assertFalse(game.act("p"))
        self.assertEqual(game.turn, 0)
        self.assertTrue(game.player.find("tree_seed"))

    def test_maximum_density(self):
        with patch.object(config, "WALL_DENSITY", 1):
            g = Game("stone", 10, 8)
        self.assertIn(g.pit, reachable(g.player.pos, g.walls, 10, 8))
        self.assertEqual(len(g.enemies), 5)

    def test_cap(self):
        from blind_roguelike.enemies import Enemy
        limit = Enemy((0, 0), "skeleton", floor=config.DEPTH_CAP + 1)
        deep = Enemy((0, 0), "skeleton", floor=999)
        self.assertEqual((limit.hp, limit.power), (deep.hp, deep.power))
