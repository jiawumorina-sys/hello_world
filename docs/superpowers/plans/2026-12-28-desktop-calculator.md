# Desktop Calculator Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a modern rounded red and blue desktop calculator.

**Architecture:** Keep calculator state and arithmetic independent of Tkinter. A Canvas-based window translates mouse and keyboard input into calculator actions and renders the resulting display.

**Tech Stack:** Python 3, tkinter, unittest.

**Spec:** docs/superpowers/specs/2026-12-28-desktop-calculator-design.md

## Global Constraints

- GUI: Tkinter + Canvas, Python 3.10+.
- Background #1B3A6B, operators and equals #FF0000, white text, lighter blue number keys.
- Basic arithmetic, decimal input, clear, backspace and keyboard input.
- Preserve the existing hello example and tests. No third-party dependencies.

## Review Focus

- Division by zero displays an error and clear recovers.
- Multiple decimal points in one entry are ignored.
- Consecutive operators replace the pending operator.
- Long input remains readable and bounded.
- Keyboard and mouse invoke the same actions.

---

### Task 1: Calculator state

**Files:**
- Create: `src/calculator.py`
- Create: `tests/test_calculator.py`

**Interfaces:**
- Produce: `Calculator()`, `Calculator.press(key: str) -> None`, `Calculator.display: str`.
- Keys are digits, `.`, `+`, `-`, `*`, `/`, `=`, `C`, and `Backspace`.

- [ ] Write tests for `2 + 3 =` yielding `5`, subtraction, multiplication, division and left-to-right chaining.
- [ ] Write tests for decimal deduplication, operator replacement, backspace, clear and new input after equals.
- [ ] Write tests for division by zero followed by clear, and input capped at 12 digits.

Use `from src.calculator import Calculator` in the tests. Each key is passed separately to `press`.

```python
def test_addition(self):
    calculator = Calculator()
    for key in ["2", "+", "3", "="]:
        calculator.press(key)
    self.assertEqual(calculator.display, "5")

def test_division_by_zero_recovers(self):
    calculator = Calculator()
    for key in ["8", "/", "0", "="]:
        calculator.press(key)
    self.assertEqual(calculator.display, "Error")
    calculator.press("C")
    self.assertEqual(calculator.display, "0")
```

For the remaining tests, assert `2 - 3 = -1`, `2 * 3 = 6`, `8 / 2 = 4`, and `2 + 3 * 4 = 20`. Assert that entering `1 . 2 . 3` displays `1.23`, `2 + * 3 =` displays `6`, and entering 13 ones displays 12 ones. Check backspace and fresh digit entry after equals.
- [ ] Run `python -m unittest tests.test_calculator -v`. Expect import failure.
- [ ] Implement the interface with an entry string, pending operand and operator, and an error state. Format whole results without a trailing decimal; ignore unsupported keys.
- [ ] Run `python -m unittest tests.test_calculator -v`. Expect all tests to pass.

### Task 2: Desktop window

**Files:**
- Create: `src/calculator_ui.py`
- Create: `tests/test_calculator_ui.py`

**Interfaces:**
- Consumes: `Calculator.press` and `Calculator.display`.
- Produce: `key_action(keysym: str, char: str) -> str | None` and `main() -> None`.

- [ ] Write tests mapping Return to `=`, Escape to `C`, BackSpace to `Backspace`, arithmetic characters to themselves and unrelated keys to None.

Import `key_action` from `src.calculator_ui` without opening a window. Test these exact mappings with `unittest` assertions.

```python
def test_key_action(self):
    self.assertEqual(key_action("Return", ""), "=")
    self.assertEqual(key_action("Escape", ""), "C")
    self.assertEqual(key_action("BackSpace", ""), "Backspace")
    self.assertEqual(key_action("plus", "+"), "+")
    self.assertIsNone(key_action("Tab", ""))
```
- [ ] Run `python -m unittest tests.test_calculator_ui -v`. Expect import failure.
- [ ] Implement the key mapping and a window with a display and rounded Canvas buttons. Use a relative import from `.calculator`. Bind both input paths to the same calculator instance. Start only under the module main guard.
- [ ] Run `python -m unittest tests.test_calculator_ui -v`. Expect all tests to pass.
- [ ] Run `python -m src.calculator_ui` and inspect button colors, rounded corners, keyboard entry and error recovery in the window.

### Task 3: Usage and verification

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: `python -m src.calculator_ui` entry point.

- [ ] Document launch instructions and supported keys in the README.
- [ ] Run `python -m unittest discover -s tests -v`. Expect all existing and new tests to pass.
- [ ] Review the diff against the design and record any GUI checks that could not be performed.
