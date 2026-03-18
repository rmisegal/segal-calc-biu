"""Simple GUI Calculator using tkinter."""

import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)
        self.root.configure(bg="#1c1c1e")
        self.expression = ""

        # Color scheme (dark theme inspired by iOS calculator)
        colors = {
            "bg": "#1c1c1e",
            "display_bg": "#1c1c1e",
            "display_fg": "#ffffff",
            "number_bg": "#505050",
            "number_fg": "#ffffff",
            "number_active": "#6e6e6e",
            "operator_bg": "#ff9f0a",
            "operator_fg": "#ffffff",
            "operator_active": "#ffc966",
            "top_bg": "#a5a5a5",
            "top_fg": "#1c1c1e",
            "top_active": "#c8c8c8",
            "equals_bg": "#ff9f0a",
            "equals_fg": "#ffffff",
        }

        # Display
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Segoe UI", 32, "bold"),
            justify="right",
            bd=0,
            relief="flat",
            state="readonly",
            readonlybackground=colors["display_bg"],
            fg=colors["display_fg"],
            disabledforeground=colors["display_fg"],
        )
        display.grid(row=0, column=0, columnspan=4, sticky="we", padx=10, pady=(15, 5), ipady=10)

        # Button layout
        buttons = [
            ("C", 1, 0), ("±", 1, 1), ("%", 1, 2), ("/", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("*", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
            ("0", 5, 0, 2), (".", 5, 2),  ("=", 5, 3),
        ]

        operators = set("/*-+=")
        top_row = {"C", "±", "%"}

        for btn in buttons:
            text, row, col = btn[0], btn[1], btn[2]
            colspan = btn[3] if len(btn) == 4 else 1

            if text in top_row:
                bg, fg, active_bg = colors["top_bg"], colors["top_fg"], colors["top_active"]
            elif text in operators:
                bg, fg, active_bg = colors["operator_bg"], colors["operator_fg"], colors["operator_active"]
            else:
                bg, fg, active_bg = colors["number_bg"], colors["number_fg"], colors["number_active"]

            b = tk.Button(
                root,
                text=text,
                font=("Segoe UI", 20, "bold"),
                width=4 if colspan == 1 else 9,
                height=2,
                bg=bg,
                fg=fg,
                activebackground=active_bg,
                activeforeground=fg,
                bd=0,
                highlightthickness=0,
                relief="flat",
                command=lambda t=text: self.on_click(t),
            )
            b.grid(row=row, column=col, columnspan=colspan, padx=3, pady=3)

        # Keyboard bindings
        root.bind("<Key>", self.on_key)

    def on_click(self, char):
        if char == "C":
            self.expression = ""
            self.display_var.set("0")
        elif char == "±":
            self._toggle_sign()
        elif char == "%":
            self._percentage()
        elif char == "=":
            self._evaluate()
        else:
            self.expression += char
            self.display_var.set(self.expression)

    def on_key(self, event):
        key = event.char
        if key in "0123456789.+-*/":
            self.on_click(key)
        elif key == "\r":
            self._evaluate()
        elif key == "\x1b":  # Escape
            self.on_click("C")

    def _evaluate(self):
        try:
            result = eval(self.expression)  # noqa: S307
            if isinstance(result, float) and result == int(result):
                result = int(result)
            self.display_var.set(str(result))
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def _toggle_sign(self):
        if self.expression:
            try:
                val = eval(self.expression)  # noqa: S307
                val = -val
                if isinstance(val, float) and val == int(val):
                    val = int(val)
                self.expression = str(val)
                self.display_var.set(self.expression)
            except Exception:
                pass

    def _percentage(self):
        if self.expression:
            try:
                val = eval(self.expression) / 100  # noqa: S307
                self.expression = str(val)
                self.display_var.set(self.expression)
            except Exception:
                pass


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
