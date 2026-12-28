import unittest

from src.calculator import Calculator


class CalculatorTests(unittest.TestCase):
    def enter(self, keys):
        calculator = Calculator()
        for key in keys:
            calculator.press(key)
        return calculator

    def test_addition(self):
        calculator = Calculator()
        for key in ["2", "+", "3", "="]:
            calculator.press(key)
        self.assertEqual(calculator.display, "5")

    def test_arithmetic_and_chaining(self):
        for keys, expected in [
            ("2-3=", "-1"), ("2*3=", "6"), ("8/2=", "4"),
            ("2+3*4=", "20"), ("1/4=", "0.25"), ("0.1+0.2=", "0.3"),
        ]:
            with self.subTest(keys=keys):
                self.assertEqual(self.enter(keys).display, expected)

    def test_duplicate_decimal_is_ignored(self):
        self.assertEqual(self.enter("1.2.3").display, "1.23")

    def test_operator_can_be_replaced(self):
        self.assertEqual(self.enter("2+*3=").display, "6")

    def test_division_by_zero_recovers(self):
        calculator = self.enter("8/0=")
        self.assertEqual(calculator.display, "Error")
        calculator.press("C")
        self.assertEqual(calculator.display, "0")
        calculator.press("7")
        self.assertEqual(calculator.display, "7")

    def test_backspace_and_clear(self):
        calculator = self.enter("123")
        calculator.press("Backspace")
        self.assertEqual(calculator.display, "12")
        calculator.press("C")
        self.assertEqual(calculator.display, "0")

    def test_digit_after_equals_starts_new_entry(self):
        self.assertEqual(self.enter("2+3=7").display, "7")

    def test_entry_is_limited_to_twelve_digits(self):
        self.assertEqual(self.enter("1111111111111").display, "111111111111")

    def test_chaining_preserves_intermediate_precision(self):
        self.assertEqual(self.enter("1/3*3=").display, "1")
        self.assertEqual(self.enter("1/3=*3=").display, "1")

    def test_equals_without_operator_ends_entry(self):
        self.assertEqual(self.enter("12=3").display, "3")
