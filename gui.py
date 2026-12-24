import tkinter as tk
from tkinter import messagebox, ttk
import math


def calculate_schedule(principal: float, annual_rate: float, years: int):
    months = years * 12
    monthly_rate = (annual_rate / 100.0) / 12.0

    if monthly_rate == 0:
        monthly_payment = principal / months
    else:
        factor = (1 + monthly_rate) ** months
        monthly_payment = principal * (monthly_rate * factor) / (factor - 1)

    balance = principal
    schedule = []
    total_payment = 0.0
    total_interest = 0.0

    for month in range(1, months + 1):
        interest = balance * monthly_rate
        principal_part = monthly_payment - interest

        if month == months:
            principal_part = balance
            payment = principal_part + interest
            balance = 0.0
        else:
            payment = monthly_payment
            balance = max(0.0, balance - principal_part)

        total_payment += payment
        total_interest += interest
        schedule.append((month, payment, interest, principal_part, balance))

    return {
        "monthly_payment": round(monthly_payment, 2),
        "total_payment": round(total_payment, 2),
        "overpayment": round(total_interest, 2),
        "schedule": schedule,
    }


class MortgageApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Калькулятор ипотеки")
        self.root.geometry("680x520")

        input_frame = ttk.LabelFrame(root, text="Параметры кредита", padding=10)
        input_frame.pack(fill="x", padx=10, pady=8)

        ttk.Label(input_frame, text="Сумма кредита (руб.):").grid(row=0, column=0, sticky="w", pady=3)
        self.principal_var = tk.StringVar(value="1000000")
        ttk.Entry(input_frame, textvariable=self.principal_var, width=22).grid(row=0, column=1, sticky="w", padx=8)

        ttk.Label(input_frame, text="Ставка (% годовых):").grid(row=1, column=0, sticky="w", pady=3)
        self.rate_var = tk.StringVar(value="10")
        ttk.Entry(input_frame, textvariable=self.rate_var, width=22).grid(row=1, column=1, sticky="w", padx=8)

        ttk.Label(input_frame, text="Срок (лет):").grid(row=2, column=0, sticky="w", pady=3)
        self.years_var = tk.StringVar(value="1")
        ttk.Entry(input_frame, textvariable=self.years_var, width=22).grid(row=2, column=1, sticky="w", padx=8)

        ttk.Button(input_frame, text="Рассчитать", command=self.calculate).grid(row=3, column=1, sticky="w", padx=8, pady=6)

        res_frame = ttk.LabelFrame(root, text="Результаты", padding=10)
        res_frame.pack(fill="x", padx=10, pady=6)

        self.monthly_lbl = ttk.Label(res_frame, text="Ежемесячный платёж: —")
        self.monthly_lbl.pack(anchor="w")
        self.total_lbl = ttk.Label(res_frame, text="Общая сумма: —")
        self.total_lbl.pack(anchor="w")
        self.over_lbl = ttk.Label(res_frame, text="Переплата: —")
        self.over_lbl.pack(anchor="w")

        table_frame = ttk.LabelFrame(root, text="График платежей", padding=10)
        table_frame.pack(fill="both", expand=True, padx=10, pady=8)

        columns = ("month", "payment", "interest", "principal", "balance")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        headers = {
            "month": "Мес.",
            "payment": "Платёж",
            "interest": "Проценты",
            "principal": "Тело",
            "balance": "Остаток",
        }
        for col, text in headers.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=115, anchor="e" if col != "month" else "center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def calculate(self) -> None:
        try:
            principal = float(self.principal_var.get().replace(" ", "").replace(",", "."))
            rate = float(self.rate_var.get().replace(",", "."))
            years = int(self.years_var.get())
            if principal <= 0 or rate < 0 or years <= 0 or math.isnan(principal) or math.isnan(rate):
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка ввода", "Проверьте сумму, ставку и срок кредита.")
            return

        data = calculate_schedule(principal, rate, years)

        self.monthly_lbl.config(text=f"Ежемесячный платёж: {data['monthly_payment']:,.2f} руб.")
        self.total_lbl.config(text=f"Общая сумма: {data['total_payment']:,.2f} руб.")
        self.over_lbl.config(text=f"Переплата: {data['overpayment']:,.2f} руб.")

        for row in self.tree.get_children():
            self.tree.delete(row)

        for month, payment, interest, principal_part, balance in data["schedule"]:
            self.tree.insert(
                "",
                "end",
                values=(
                    month,
                    f"{payment:,.2f}",
                    f"{interest:,.2f}",
                    f"{principal_part:,.2f}",
                    f"{balance:,.2f}",
                ),
            )


if __name__ == "__main__":
    root = tk.Tk()
    MortgageApp(root)
    root.mainloop()