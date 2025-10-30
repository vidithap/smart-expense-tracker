# 🧾 Smart Expense Tracker (GUI Version)

## 📌 Overview  
Smart Expense Tracker is a simple and interactive **Python desktop application** that helps you manage your daily expenses with ease.  
It provides a clean graphical interface built using **Tkinter**, automatically saves expense data in a **CSV file**, and visualizes spending patterns using **Matplotlib pie charts**.

---

## 🚀 Features  
- ➕ Add, view, and manage expenses in an easy-to-use interface  
- 💾 Data saved automatically to a CSV file (`data/expenses.csv`)  
- 📊 Pie chart visualization for expense distribution by category  
- 🧹 Clear all data with one click  
- 📁 Organized folder structure:
  - `data/` → stores expense records  
  - `reports/` → stores generated pie charts  

---

## 🛠️ Technologies Used  
- **Python 3.x**  
- **Tkinter** — for GUI interface  
- **Matplotlib** — for visualization  
- **CSV module** — for data storage  
- **Pathlib** — for file management  

---

## 📁 Installation & Setup  

```bash
# Clone this repository
git clone https://github.com/yourusername/smart-expense-tracker.git
cd smart-expense-tracker

# (Optional) Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate      # On Windows
source venv/bin/activate   # On macOS/Linux

# Install required dependencies
pip install -r requirements.txt

# Run the application
python expense_tracker_gui.py

🧩 Folder Structure

SET/
├── data/
│   └── expenses.csv              # Stores all expense records in CSV format
├── reports/
│   └── expense_pie_chart.png     # Auto-generated expense category pie chart
├── expense_tracker_gui.py        # Main GUI application file
├── requirements.txt              # List of dependencies (e.g., matplotlib)
└── README.md 

📸 Screenshots

Application Interface
Shows the main expense tracker window where you can add expenses and generate visual reports.
![GUI Screenshot](screenshots/gui_preview.png)

Expense Pie Chart
Automatically generated pie chart representing expenses by category.
![Pie Chart](screenshots/piechart.png)

💡 Future Enhancements

Add database support (e.g., SQLite or MySQL) instead of CSV files.
Include monthly/weekly expense summaries.
Add user authentication for multiple profiles.
Export reports as PDF.
Integrate voice input or OCR for reading bills.

👩‍💻 Author

** Viditha P **
Created this project while exploring Python GUI development.
