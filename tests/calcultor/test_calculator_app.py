import unittest


class CalculatorAppTests(unittest.TestCase):
    def test_packaged_entry_point_exposes_main(self):
        from src.calculator.calculator_app import main
        from src.calculator.calculator_ui import main as ui_main

        self.assertIs(main, ui_main)
