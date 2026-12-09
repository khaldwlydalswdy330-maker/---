"""محول وحدات بسيط للطول والكتلة والزمن باستخدام Tkinter."""
import tkinter as tk
from tkinter import ttk, messagebox

UNITS = {
    "الطول": {"ملليمتر": 0.001, "سنتيمتر": 0.01, "متر": 1.0, "كيلومتر": 1000.0, "ميل": 1609.344},
    "الكتلة": {"جرام": 0.001, "كيلوجرام": 1.0, "طن": 1000.0, "أونصة": 0.028349523125, "رطل": 0.45359237},
    "الزمن": {"ثانية": 1.0, "دقيقة": 60.0, "ساعة": 3600.0, "يوم": 86400.0},
}


def convert_units(value, source_unit, target_unit, category):
    """حوّل قيمة إلى الوحدة المطلوبة بالاعتماد على معامل الوحدة الأساسية."""
    units = UNITS[category]
    return value * units[source_unit] / units[target_unit]


class UnitConverter:
    def __init__(self, root):
        self.root = root
        root.title("محول الوحدات")
        root.geometry("470x430")
        root.resizable(False, False)
        root.configure(bg="#f2f6fc")
        style = ttk.Style()
        style.configure("TLabel", font=("Arial", 11), background="#f2f6fc")
        style.configure("TButton", font=("Arial", 11, "bold"), padding=7)
        style.configure("TCombobox", font=("Arial", 11), padding=5)

        ttk.Label(root, text="محول الوحدات", font=("Arial", 22, "bold")).pack(pady=(24, 5))
        ttk.Label(root, text="حوّل الطول أو الكتلة أو الزمن بسهولة").pack(pady=(0, 20))

        form = tk.Frame(root, bg="#f2f6fc")
        form.pack(fill="x", padx=55)
        self.category = tk.StringVar(value="الطول")
        self.source = tk.StringVar()
        self.target = tk.StringVar()
        self.value = tk.StringVar()

        self._label(form, "نوع الوحدات", 0)
        self.category_box = ttk.Combobox(form, textvariable=self.category, values=list(UNITS), state="readonly", justify="right")
        self.category_box.grid(row=0, column=0, sticky="ew", pady=5)
        self.category_box.bind("<<ComboboxSelected>>", self.update_units)

        self._label(form, "القيمة", 1)
        ttk.Entry(form, textvariable=self.value, justify="right", font=("Arial", 12)).grid(row=1, column=0, sticky="ew", pady=5)

        self._label(form, "من وحدة", 2)
        self.source_box = ttk.Combobox(form, textvariable=self.source, state="readonly", justify="right")
        self.source_box.grid(row=2, column=0, sticky="ew", pady=5)

        self._label(form, "إلى وحدة", 3)
        self.target_box = ttk.Combobox(form, textvariable=self.target, state="readonly", justify="right")
        self.target_box.grid(row=3, column=0, sticky="ew", pady=5)
        form.columnconfigure(0, weight=1)

        ttk.Button(root, text="حوّل", command=self.convert).pack(pady=18)
        self.result = tk.Label(root, text="أدخل القيمة واختر الوحدات", font=("Arial", 13, "bold"),
                               bg="white", fg="#1d4ed8", padx=16, pady=14, wraplength=380)
        self.result.pack(fill="x", padx=45)
        self.update_units()

    @staticmethod
    def _label(parent, text, row):
        ttk.Label(parent, text=text).grid(row=row, column=1, sticky="e", padx=(12, 0), pady=5)

    def update_units(self, _event=None):
        choices = list(UNITS[self.category.get()])
        self.source_box["values"] = choices
        self.target_box["values"] = choices
        self.source.set(choices[0])
        self.target.set(choices[1] if len(choices) > 1 else choices[0])

    def convert(self):
        try:
            number = float(self.value.get().strip().replace(",", "."))
        except ValueError:
            messagebox.showerror("قيمة غير صحيحة", "أدخل رقماً صحيحاً أو عشرياً.")
            return
        answer = convert_units(number, self.source.get(), self.target.get(), self.category.get())
        self.result.config(text=f"{number:g} {self.source.get()} = {answer:,.6g} {self.target.get()}")


if __name__ == "__main__":
    app = tk.Tk()
    UnitConverter(app)
    app.mainloop()
