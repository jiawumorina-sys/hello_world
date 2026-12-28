from decimal import Decimal, DecimalException


class Calculator:
    def __init__(self):
        self._clear()

    def _clear(self):
        self.display = "0"
        self._operand = None
        self._operator = None
        self._result = None
        self._new_entry = True

    def press(self, key: str) -> None:
        if key == "C":
            self._clear()
            return
        if self.display == "Error":
            return
        if len(key) == 1 and key in "0123456789":
            self._result = None
            entry = "0" if self._new_entry else self.display
            if sum(character.isdigit() for character in entry) < 12 or entry == "0":
                self.display = key if entry == "0" else entry + key
            self._new_entry = False
        elif key == ".":
            if self._new_entry:
                self._result = None
                self.display = "0."
                self._new_entry = False
            elif "." not in self.display:
                self.display += "."
        elif key == "Backspace":
            if not self._new_entry:
                self.display = self.display[:-1] or "0"
                if self.display == "-":
                    self.display = "0"
        elif key in ("+", "-", "*", "/"):
            if self._operator and not self._new_entry:
                if not self._calculate():
                    return
            self._operand = self._result if self._result is not None else Decimal(self.display)
            self._operator = key
            self._new_entry = True
        elif key == "=" and self._operator and not self._new_entry:
            if self._calculate():
                self._operator = None
                self._new_entry = True
        elif key == "=" and not self._operator:
            self._new_entry = True

    def _calculate(self) -> bool:
        right = Decimal(self.display)
        try:
            if self._operator == "+":
                result = self._operand + right
            elif self._operator == "-":
                result = self._operand - right
            elif self._operator == "*":
                result = self._operand * right
            else:
                result = self._operand / right
            self._result = result
            rounded = Decimal(format(result, ".12g"))
            if rounded == 0:
                self.display = "0"
            elif -6 <= rounded.adjusted() < 12:
                self.display = format(rounded, "f")
                if "." in self.display:
                    self.display = self.display.rstrip("0").rstrip(".")
            else:
                self.display = format(rounded.normalize(), "E")
            return True
        except DecimalException:
            self.display = "Error"
            self._operator = None
            self._new_entry = True
            return False
