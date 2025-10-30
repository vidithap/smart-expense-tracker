import tkinter as tk
from tkinter import ttk, messagebox
import csv
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt

# --- Setup file path ---
data_folder = Path("data")
reports_folder = Path("reports")

# Make sure both folders exist
data_folder.mkdir(exist_ok=True)
reports_folder.mkdir(exist_ok=True)

DATA_FILE = data_folder / "expenses.csv"
REPORT_FILE = reports_folder / "expense_pie_chart.png"

# --- Functions ---
def add_expense():
    amount = amount_entry.get()
    category = category_entry.get()
    desc = desc_entry.get()

    if not amount or not category:
        messagebox.showerror("Error", "Please enter amount and category!")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number!")
        return

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save to CSV
    with open(DATA_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, desc])

    # Clear inputs
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)

    # Refresh table & total
    load_expenses()

def load_expenses():
    for row in tree.get_children():
        tree.delete(row)

    total = 0
    if DATA_FILE.exists():
        with open(DATA_FILE, newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                tree.insert("", tk.END, values=row)
                try:
                    total += float(row[1])
                except:
                    pass
    total_label.config(text=f"Total Expenses: ₹{total:.2f}")

def clear_data():
    # Delete the expenses CSV file if it exists
    if DATA_FILE.exists():
        DATA_FILE.unlink()

    # Delete the pie chart image if it exists
    pie_chart_path = Path("reports/expense_pie_chart.png")
    if pie_chart_path.exists():
        pie_chart_path.unlink()

    # Refresh UI
    load_expenses()
    messagebox.showinfo("Cleared", "All expenses and reports have been cleared.")

def show_pie_chart():
    if not DATA_FILE.exists():
        messagebox.showerror("Error", "No expenses found!")
        return

    category_totals = {}
    with open(DATA_FILE, newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            try:
                amount = float(row[1])
                category = row[2]
                category_totals[category] = category_totals.get(category, 0) + amount
            except:
                continue

    if not category_totals:
        messagebox.showinfo("No Data", "No expenses available for chart.")
        return

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    # --- Create and Save Pie Chart ---
    plt.figure(figsize=(6, 6))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=140)
    plt.title("Expense Distribution by Category")

    output_file = Path("reports/expense_pie_chart.png")
    plt.savefig(output_file, bbox_inches="tight")
    plt.show()

    messagebox.showinfo("Saved", f"Pie chart saved as {output_file.resolve()}")

# --- GUI Setup ---
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("720x580")
root.config(bg="#f4f4f4")

# --- Input Frame ---
frame = tk.Frame(root, bg="#f4f4f4")
frame.pack(pady=10)

tk.Label(frame, text="Amount:", bg="#f4f4f4").grid(row=0, column=0, padx=5, pady=5)
amount_entry = tk.Entry(frame)
amount_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Category:", bg="#f4f4f4").grid(row=0, column=2, padx=5, pady=5)
category_entry = tk.Entry(frame)
category_entry.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame, text="Description:", bg="#f4f4f4").grid(row=0, column=4, padx=5, pady=5)
desc_entry = tk.Entry(frame, width=25)
desc_entry.grid(row=0, column=5, padx=5, pady=5)

tk.Button(frame, text="Add Expense", command=add_expense, bg="#0078D7", fg="white").grid(row=0, column=6, padx=10)
tk.Button(frame, text="Clear All", command=clear_data, bg="#D9534F", fg="white").grid(row=0, column=7, padx=10)

# --- Table Frame ---
columns = ("Date", "Amount", "Category", "Description")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
tree.pack(expand=True, fill="both", padx=20, pady=10)

# --- Total + Pie Chart Button ---
bottom_frame = tk.Frame(root, bg="#f4f4f4")
bottom_frame.pack(pady=10)

total_label = tk.Label(bottom_frame, text="Total Expenses: ₹0.00", bg="#f4f4f4", font=("Arial", 12, "bold"))
total_label.grid(row=0, column=0, padx=10)

pie_button = tk.Button(bottom_frame, text="Show Pie Chart", command=show_pie_chart, bg="#28A745", fg="white")
pie_button.grid(row=0, column=1, padx=10)

load_expenses()

root.mainloop()
