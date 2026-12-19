import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from blind_roguelike import ui, world


class Baseline(unittest.TestCase):
    def test_seed(self):
        self.assertEqual(world.derive_seed("a", "walls"), world.derive_seed("a", "walls"))
        self.assertNotEqual(world.derive_seed("a", "walls"), world.derive_seed("a", "moves"))

    def test_menu(self):
        with redirect_stdout(StringIO()), patch("builtins.input", side_effect=[
            "2", "forest", "3", "1", "100", "1"
        ]):
            self.assertEqual(ui.menu_get_seed(), ("forest", 10, 60))

    def test_languages(self):
        self.assertEqual(ui.TEXT["ru"]["item_names"]["compass"], "компас")
        self.assertEqual(ui.TEXT["en"]["item_names"]["compass"], "compass")
