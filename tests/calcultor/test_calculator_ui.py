import tkinter as tk
import unittest

from src.calculator import calculator_ui
from src.calculator.calculator_ui import key_action


class KeyboardTests(unittest.TestCase):
    def test_control_keys(self):
        self.assertEqual(key_action("Return", ""), "=")
        self.assertEqual(key_action("KP_Enter", ""), "=")
        self.assertEqual(key_action("Escape", ""), "C")
        self.assertEqual(key_action("BackSpace", ""), "Backspace")

    def test_calculator_characters(self):
        for character in "0123456789.+-*/=":
            with self.subTest(character=character):
                self.assertEqual(key_action("", character), character)

    def test_unrelated_keys_are_ignored(self):
        self.assertIsNone(key_action("Tab", "\t"))
        self.assertIsNone(key_action("a", "a"))


class WindowTests(unittest.TestCase):
    def test_long_display_fits_at_high_scaling(self):
        try:
            root = tk.Tk()
        except tk.TclError as error:
            self.skipTest(str(error))
        self.addCleanup(root.destroy)
        root.tk.call("tk", "scaling", 2.0)
        window = calculator_ui.CalculatorWindow(root)
        root.update()
        for _ in range(12):
            window.canvas.event_generate("<Button-1>", x=60, y=386)
        root.update()
        left, _, right, _ = window.canvas.bbox("display")
        self.assertGreaterEqual(left, 20)
        self.assertLessEqual(right, 380)

    def test_clicks_update_visible_display(self):
        try:
            root = tk.Tk()
        except tk.TclError as error:
            self.skipTest(str(error))
        self.addCleanup(root.destroy)
        window = calculator_ui.CalculatorWindow(root)
        root.update()
        for x, y in [(60, 386), (345, 322), (155, 386), (345, 386)]:
            window.canvas.event_generate("<Button-1>", x=x, y=y)
            root.update()
        self.assertEqual(window.canvas.itemcget("display", "text"), "3")
