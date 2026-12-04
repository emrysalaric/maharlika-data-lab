import csv
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from collections import Counter

# -----------------------------
# DataLab Python v0.1
# A beginner-friendly data dashboard
# -----------------------------

SAMPLE_DATA = [
    {"company": "Northstar Media", "industry": "Marketing", "leads": 120, "contacted": 95, "replies": 18, "meetings": 7, "status": "Active"},
    {"company": "Atlas Commerce", "industry": "E-commerce", "leads": 85, "contacted": 70, "replies": 14, "meetings": 5, "status": "Active"},
    {"company": "Cobalt Systems", "industry": "Technology", "leads": 150, "contacted": 110, "replies": 21, "meetings": 9, "status": "Active"},
    {"company": "Harbor Health", "industry": "Healthcare", "leads": 60, "contacted": 44, "replies": 7, "meetings": 2, "status": "Paused"},
    {"company": "Summit Finance", "industry": "Finance", "leads": 105, "contacted": 88, "replies": 16, "meetings": 6, "status": "Active"},
    {"company": "Verde Logistics", "industry": "Logistics", "leads": 90, "contacted": 61, "replies": 9, "meetings": 3, "status": "Active"},
    {"company": "Orbit Education", "industry": "Education", "leads": 72, "contacted": 55, "replies": 12, "meetings": 4, "status": "Testing"},
    {"company": "Crown Hospitality", "industry": "Hospitality", "leads": 48, "contacted": 30, "replies": 5, "meetings": 1, "status": "Paused"},
]

data = SAMPLE_DATA.copy()


def total(column, rows):
    return sum(int(row[column]) for row in rows)


def render(rows=None):
    if rows is None:
        rows = data

    # Metrics
    leads = total("leads", rows)
    contacted = total("contacted", rows)
    replies = total("replies", rows)
    meetings = total("meetings", rows)
    conversion = (meetings / leads * 100) if leads else 0

    total_value.set(f"{leads:,}")
    contacted_value.set(f"{contacted:,}")
    replies_value.set(f"{replies:,}")
    meetings_value.set(f"{meetings:,}")
    conversion_value.set(f"{conversion:.1f}%")

    # Table
    for item in table.get_children():
        table.delete(item)

    for row in rows:
        table.insert(
            "",
            "end",
            values=(
                row["company"],
                row["industry"],
                row["leads"],
                row["contacted"],
                row["replies"],
                row["meetings"],
                row["status"],
            ),
        )

    # Insights
    if rows:
        best = max(rows, key=lambda r: int(r["meetings"]) / int(r["leads"]) if int(r["leads"]) else 0)
        industries = Counter(row["industry"] for row in rows)
        largest_industry, industry_count = industries.most_common(1)[0]

        insights_text.set(
            f"• {leads:,} total leads are in the current view.\n"
            f"• {meetings:,} meetings were recorded ({conversion:.1f}% lead-to-meeting conversion).\n"
            f"• {best['company']} has the strongest meeting conversion in this view.\n"
            f"• {largest_industry} is the largest industry group ({industry_count} records)."
        )
    else:
        insights_text.set("• No records match the current search.")


def search_data(*args):
    query = search_var.get().lower().strip()

    if not query:
        render(data)
        return

    filtered = []
    for row in data:
        if any(query in str(value).lower() for value in row.values()):
            filtered.append(row)

    render(filtered)


def load_csv():
    global data

    path = filedialog.askopenfilename(
        title="Choose a CSV file",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )

    if not path:
        return

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            required = ["company", "industry", "leads", "contacted", "replies", "meetings", "status"]

            if not reader.fieldnames or not all(column in reader.fieldnames for column in required):
                raise ValueError("CSV must contain: " + ", ".join(required))

            loaded = []
            for row in reader:
                for column in ["leads", "contacted", "replies", "meetings"]:
                    row[column] = int(row[column] or 0)
                loaded.append(row)

        data = loaded
        source_label.set(f"Loaded: {path}")
        search_var.set("")
        render(data)

    except Exception as error:
        messagebox.showerror("Could not load CSV", str(error))


# -----------------------------
# Interface
# -----------------------------

root = tk.Tk()
root.title("DataLab Python v0.1")
root.geometry("1150x720")
root.minsize(900, 600)

style = ttk.Style()
style.configure("Title.TLabel", font=("Segoe UI", 24, "bold"))
style.configure("Subtitle.TLabel", font=("Segoe UI", 10))
style.configure("Metric.TLabel", font=("Segoe UI", 20, "bold"))
style.configure("MetricName.TLabel", font=("Segoe UI", 9))

header = ttk.Frame(root, padding=20)
header.pack(fill="x")

ttk.Label(header, text="DATALAB", foreground="#0088aa").pack(anchor="w")
ttk.Label(header, text="DataLab Python v0.1", style="Title.TLabel").pack(anchor="w")
ttk.Label(
    header,
    text="A beginner-friendly business data laboratory.",
    style="Subtitle.TLabel",
).pack(anchor="w", pady=(3, 12))

toolbar = ttk.Frame(header)
toolbar.pack(fill="x")

ttk.Button(toolbar, text="Load CSV", command=load_csv).pack(side="left")

search_var = tk.StringVar()
search_var.trace_add("write", search_data)

ttk.Label(toolbar, text="  Search:").pack(side="left")
ttk.Entry(toolbar, textvariable=search_var, width=35).pack(side="left", padx=5)

source_label = tk.StringVar(value="Using built-in sample dataset.")
ttk.Label(toolbar, textvariable=source_label).pack(side="right")

# Metrics
metrics = ttk.Frame(root, padding=(20, 0, 20, 15))
metrics.pack(fill="x")

metric_data = [
    ("TOTAL LEADS", "total_value"),
    ("CONTACTED", "contacted_value"),
    ("REPLIES", "replies_value"),
    ("MEETINGS", "meetings_value"),
    ("CONVERSION", "conversion_value"),
]

total_value = tk.StringVar()
contacted_value = tk.StringVar()
replies_value = tk.StringVar()
meetings_value = tk.StringVar()
conversion_value = tk.StringVar()

variables = {
    "total_value": total_value,
    "contacted_value": contacted_value,
    "replies_value": replies_value,
    "meetings_value": meetings_value,
    "conversion_value": conversion_value,
}

for name, variable_name in metric_data:
    box = ttk.LabelFrame(metrics, text=name, padding=12)
    box.pack(side="left", fill="both", expand=True, padx=4)
    ttk.Label(box, textvariable=variables[variable_name], style="Metric.TLabel").pack()

# Table
table_frame = ttk.LabelFrame(root, text="Data Table", padding=10)
table_frame.pack(fill="both", expand=True, padx=20, pady=5)

columns = ("company", "industry", "leads", "contacted", "replies", "meetings", "status")
table = ttk.Treeview(table_frame, columns=columns, show="headings")

headings = {
    "company": "Company",
    "industry": "Industry",
    "leads": "Leads",
    "contacted": "Contacted",
    "replies": "Replies",
    "meetings": "Meetings",
    "status": "Status",
}

for column in columns:
    table.heading(column, text=headings[column])
    table.column(column, width=130)

scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
table.configure(yscrollcommand=scrollbar.set)

table.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Insights
insight_frame = ttk.LabelFrame(root, text="DataLab Insights", padding=12)
insight_frame.pack(fill="x", padx=20, pady=(5, 20))

insights_text = tk.StringVar()
ttk.Label(insight_frame, textvariable=insights_text, justify="left").pack(anchor="w")

render()

root.mainloop()
