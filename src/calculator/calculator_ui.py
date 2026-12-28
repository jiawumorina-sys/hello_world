import tkinter as tk

from .calculator import Calculator


def key_action(keysym: str, char: str) -> str | None:
    controls = {"Return": "=", "KP_Enter": "=", "Escape": "C", "BackSpace": "Backspace"}
    if keysym in controls:
        return controls[keysym]
    if len(char) == 1 and char in "0123456789.+-*/=":
        return char
    return None


class CalculatorWindow:
    BACKGROUND = "#1B3A6B"
    NUMBER = "#285391"
    OPERATOR = "#FF0000"
    UTILITY = "#355B91"
    DISPLAY = "#142D55"

    def __init__(self, root: tk.Tk):
        self.root = root
        self.calculator = Calculator()
        self._buttons = []
        root.title("红蓝计算器")
        root.resizable(False, False)
        self.canvas = tk.Canvas(
            root, width=400, height=497, background=self.BACKGROUND,
            highlightthickness=0,
        )
        self.canvas.pack()
        self.canvas.create_text(
            20, 24, text="CALCULATOR", anchor="w", fill="white",
            font=("Segoe UI", 11, "bold"),
        )
        self._rounded_rectangle(16, 45, 384, 148, 18, self.DISPLAY)
        self.canvas.create_text(
            365, 97, text="0", anchor="e", fill="white",
            font=("Segoe UI", 32), tags=("display",),
        )
        self._fit_display()
        layout = [
            ("C", 0, 0, 1, 1), ("Backspace", 1, 0, 1, 1),
            ("/", 2, 0, 1, 1), ("*", 3, 0, 1, 1),
            ("7", 0, 1, 1, 1), ("8", 1, 1, 1, 1),
            ("9", 2, 1, 1, 1), ("-", 3, 1, 1, 1),
            ("4", 0, 2, 1, 1), ("5", 1, 2, 1, 1),
            ("6", 2, 2, 1, 1), ("+", 3, 2, 1, 1),
            ("1", 0, 3, 1, 1), ("2", 1, 3, 1, 1),
            ("3", 2, 3, 1, 1), ("=", 3, 3, 1, 2),
            ("0", 0, 4, 2, 1), (".", 2, 4, 1, 1),
        ]
        labels = {"/": "÷", "*": "×", "-": "−", "Backspace": "⌫"}
        for key, column, row, columns, rows in layout:
            x, y = 16 + column * 95, 167 + row * 64
            right, bottom = x + columns * 95 - 12, y + rows * 64 - 10
            color = self.OPERATOR if key in ("+", "-", "*", "/", "=") else (
                self.UTILITY if key in ("C", "Backspace") else self.NUMBER
            )
            self._rounded_rectangle(x, y, right, bottom, 15, color)
            self.canvas.create_text(
                (x + right) / 2, (y + bottom) / 2,
                text=labels.get(key, key), fill="white", font=("Segoe UI", 20, "bold"),
            )
            self._buttons.append((x, y, right, bottom, key))
        self.canvas.bind("<Button-1>", self._click)
        root.bind("<KeyPress>", self._key)

    def _rounded_rectangle(self, x, y, right, bottom, radius, color):
        points = [
            x + radius, y, right - radius, y, right, y, right, y + radius,
            right, bottom - radius, right, bottom, right - radius, bottom,
            x + radius, bottom, x, bottom, x, bottom - radius, x, y + radius, x, y,
        ]
        self.canvas.create_polygon(points, smooth=True, fill=color, outline="")

    def _click(self, event):
        for x, y, right, bottom, key in self._buttons:
            if x <= event.x <= right and y <= event.y <= bottom:
                self._press(key)
                break

    def _key(self, event):
        action = key_action(event.keysym, event.char)
        if action is not None:
            self._press(action)
            return "break"
        return None

    def _press(self, key):
        self.calculator.press(key)
        self.canvas.itemconfigure("display", text=self.calculator.display)
        self._fit_display()

    def _fit_display(self):
        for size in range(32, 5, -1):
            self.canvas.itemconfigure("display", font=("Segoe UI", size))
            left, top, right, bottom = self.canvas.bbox("display")
            if left >= 24 and top >= 50 and right <= 380 and bottom <= 144:
                break


def main() -> None:
    root = tk.Tk()
    CalculatorWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
