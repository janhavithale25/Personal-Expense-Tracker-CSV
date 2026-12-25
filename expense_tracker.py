
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("1100x720")
        self.root.minsize(950, 650)
        self.root.configure(bg="#101827")

        self.expenses = []

        self.setup_style()
        self.load_expenses()
        self.create_header()
        self.create_dashboard()
        self.create_form()
        self.create_filters()
        self.create_table()
        self.create_summary()
        self.refresh()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#1e293b",
            foreground="white",
            fieldbackground="#1e293b",
            rowheight=32,
            font=("Arial", 10)
        )
        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Arial", 10, "bold")
        )
        style.map(
            "Treeview",
            background=[("selected", "#0d9488")]
        )

    def load_expenses(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        self.expenses.append(row)
            except (OSError, csv.Error):
                messagebox.showerror("Error", "Could not read expenses.csv")

    def save_expenses(self):
        try:
            with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
                fields = ["date", "category", "amount", "description"]
                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(self.expenses)
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def create_header(self):
        header = tk.Frame(self.root, bg="#101827")
        header.pack(fill="x", padx=25, pady=18)

        tk.Label(
            header,
            text="PERSONAL EXPENSE TRACKER",
            font=("Arial", 22, "bold"),
            fg="#2dd4bf",
            bg="#101827"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Manage your daily expenses smartly",
            font=("Arial", 11),
            fg="#94a3b8",
            bg="#101827"
        ).pack(anchor="w", pady=5)

    def create_dashboard(self):
        dashboard = tk.Frame(self.root, bg="#101827")
        dashboard.pack(fill="x", padx=20, pady=5)

        self.total_label = self.create_card(
            dashboard, "TOTAL EXPENSE", "₹0.00", 0
        )
        self.count_label = self.create_card(
            dashboard, "TRANSACTIONS", "0", 1
        )
        self.average_label = self.create_card(
            dashboard, "AVERAGE EXPENSE", "₹0.00", 2
        )
        self.category_label = self.create_card(
            dashboard, "TOP CATEGORY", "-", 3
        )

    def create_card(self, parent, title, value, column):
        card = tk.Frame(parent, bg="#1e293b", padx=15, pady=15)
        card.grid(row=0, column=column, padx=7, sticky="nsew")
        parent.grid_columnconfigure(column, weight=1)

        tk.Label(
            card, text=title, fg="#94a3b8",
            bg="#1e293b", font=("Arial", 9, "bold")
        ).pack(anchor="w")

        label = tk.Label(
            card, text=value, fg="#2dd4bf",
            bg="#1e293b", font=("Arial", 17, "bold")
        )
        label.pack(anchor="w", pady=8)
        return label

    def create_form(self):
        frame = tk.LabelFrame(
            self.root, text=" Add New Expense ",
            bg="#172235", fg="#2dd4bf",
            font=("Arial", 11, "bold"),
            padx=12, pady=12
        )
        frame.pack(fill="x", padx=25, pady=12)

        tk.Label(frame, text="Date (YYYY-MM-DD)",
                 bg="#172235", fg="white").grid(row=0, column=0, padx=5)
        self.date_entry = tk.Entry(frame, width=16)
        self.date_entry.insert(0, datetime.today().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=1, column=0, padx=5, pady=8)

        tk.Label(frame, text="Category",
                 bg="#172235", fg="white").grid(row=0, column=1, padx=5)
        self.category_entry = ttk.Combobox(
            frame,
            values=["Food", "Travel", "Shopping", "Education",
                    "Bills", "Health", "Entertainment", "Other"],
            width=17
        )
        self.category_entry.grid(row=1, column=1, padx=5, pady=8)
        self.category_entry.set("Food")

        tk.Label(frame, text="Amount (₹)",
                 bg="#172235", fg="white").grid(row=0, column=2, padx=5)
        self.amount_entry = tk.Entry(frame, width=15)
        self.amount_entry.grid(row=1, column=2, padx=5, pady=8)

        tk.Label(frame, text="Description",
                 bg="#172235", fg="white").grid(row=0, column=3, padx=5)
        self.description_entry = tk.Entry(frame, width=25)
        self.description_entry.grid(row=1, column=3, padx=5, pady=8)

        tk.Button(
            frame, text="+ ADD EXPENSE",
            bg="#0d9488", fg="white",
            font=("Arial", 10, "bold"),
            relief="flat", padx=12,
            command=self.add_expense
        ).grid(row=1, column=4, padx=12)

    def add_expense(self):
        date = self.date_entry.get().strip()
        category = self.category_entry.get().strip()
        amount = self.amount_entry.get().strip()
        description = self.description_entry.get().strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            value = float(amount)
            if value <= 0 or not category:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Invalid Input",
                "Enter a valid date, category and positive amount."
            )
            return

        self.expenses.append({
            "date": date,
            "category": category,
            "amount": f"{value:.2f}",
            "description": description
        })

        self.save_expenses()
        self.amount_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.refresh()
        messagebox.showinfo("Success", "Expense added successfully!")

    def create_filters(self):
        frame = tk.Frame(self.root, bg="#101827")
        frame.pack(fill="x", padx=25, pady=8)

        tk.Label(
            frame, text="Search / Filter:",
            bg="#101827", fg="white",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(frame, width=22)
        self.search_entry.pack(side="left", padx=5)

        self.filter_category = ttk.Combobox(
            frame, width=17,
            values=["All", "Food", "Travel", "Shopping",
                    "Education", "Bills", "Health",
                    "Entertainment", "Other"]
        )
        self.filter_category.set("All")
        self.filter_category.pack(side="left", padx=5)

        tk.Button(
            frame, text="APPLY FILTER",
            bg="#2563eb", fg="white",
            command=self.refresh
        ).pack(side="left", padx=5)

        tk.Button(
            frame, text="RESET",
            bg="#475569", fg="white",
            command=self.reset_filters
        ).pack(side="left", padx=5)

        tk.Button(
            frame, text="EXPORT CSV",
            bg="#0d9488", fg="white",
            command=self.export_csv
        ).pack(side="right", padx=5)

        tk.Button(
            frame, text="DELETE SELECTED",
            bg="#dc2626", fg="white",
            command=self.delete_expense
        ).pack(side="right", padx=5)

    def create_table(self):
        frame = tk.Frame(self.root, bg="#101827")
        frame.pack(fill="both", expand=True, padx=25, pady=8)

        columns = ("Date", "Category", "Amount", "Description")

        self.table = ttk.Treeview(
            frame, columns=columns, show="headings"
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center", width=160)

        self.table.column("Description", width=300)

        scrollbar = ttk.Scrollbar(
            frame, orient="vertical",
            command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_summary(self):
        self.summary_frame = tk.LabelFrame(
            self.root, text=" Category-wise Summary ",
            bg="#172235", fg="#2dd4bf",
            font=("Arial", 11, "bold"),
            padx=10, pady=8
        )
        self.summary_frame.pack(fill="x", padx=25, pady=12)

        self.summary_text = tk.Label(
            self.summary_frame,
            text="No expenses recorded yet.",
            bg="#172235", fg="white",
            font=("Arial", 10),
            justify="left"
        )
        self.summary_text.pack(anchor="w")

    def refresh(self):
        self.table.delete(*self.table.get_children())

        search = self.search_entry.get().lower() if hasattr(
            self, "search_entry"
        ) else ""
        category = self.filter_category.get() if hasattr(
            self, "filter_category"
        ) else "All"

        filtered = []

        for expense in self.expenses:
            matches_search = (
                search in expense["description"].lower()
                or search in expense["category"].lower()
                or search in expense["date"].lower()
            )
            matches_category = (
                category == "All" or expense["category"] == category
            )

            if matches_search and matches_category:
                filtered.append(expense)

        for expense in filtered:
            self.table.insert(
                "", "end",
                values=(
                    expense["date"],
                    expense["category"],
                    f"₹{float(expense['amount']):,.2f}",
                    expense["description"]
                )
            )

        self.update_dashboard()
        self.update_summary()

    def update_dashboard(self):
        total = sum(float(e["amount"]) for e in self.expenses)
        count = len(self.expenses)
        average = total / count if count else 0

        category_totals = defaultdict(float)
        for expense in self.expenses:
            category_totals[expense["category"]] += float(
                expense["amount"]
            )

        top = max(category_totals, key=category_totals.get) if (
            category_totals
        ) else "-"

        self.total_label.config(text=f"₹{total:,.2f}")
        self.count_label.config(text=str(count))
        self.average_label.config(text=f"₹{average:,.2f}")
        self.category_label.config(text=top)

    def update_summary(self):
        totals = defaultdict(float)

        for expense in self.expenses:
            totals[expense["category"]] += float(expense["amount"])

        if not totals:
            self.summary_text.config(
                text="No expenses recorded yet."
            )
            return

        lines = []
        for category, amount in sorted(
            totals.items(), key=lambda item: item[1], reverse=True
        ):
            lines.append(f"• {category}: ₹{amount:,.2f}")

        self.summary_text.config(text="\n".join(lines))

    def delete_expense(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Select Expense", "Please select an expense first."
            )
            return

        if not messagebox.askyesno(
            "Confirm", "Delete selected expense?"
        ):
            return

        values = self.table.item(selected[0], "values")
        date, category, amount, description = values

        for i, expense in enumerate(self.expenses):
            if (
                expense["date"] == date
                and expense["category"] == category
                and f"₹{float(expense['amount']):,.2f}" == amount
                and expense["description"] == description
            ):
                self.expenses.pop(i)
                break

        self.save_expenses()
        self.refresh()

    def reset_filters(self):
        self.search_entry.delete(0, tk.END)
        self.filter_category.set("All")
        self.refresh()

    def export_csv(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="my_expenses.csv"
        )

        if not path:
            return

        try:
            with open(path, "w", newline="", encoding="utf-8") as file:
                fields = ["date", "category", "amount", "description"]
                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(self.expenses)

            messagebox.showinfo(
                "Export Complete", "CSV file exported successfully!"
            )
        except OSError as error:
            messagebox.showerror("Export Error", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
