# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from statistics import mean

folder = Path(__file__).resolve().parent
csv_file = folder / "students.csv"

def create_csv():
    rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        [1, "Aarav", "CSE", 88, "Pass"],
        [2, "Meera", "ECE", 76, "Pass"],
        [3, "Kabir", "CSE", 92, "Pass"],
        [4, "Diya", "IT", 64, "Pass"],
        [5, "Ishaan", "ECE", 45, "Fail"],
        [6, "Anaya", "CSE", 81, "Pass"],
        [7, "Rohan", "IT", 58, "Pass"],
        [8, "Sara", "ECE", 95, "Pass"],
        [9, "Vivaan", "CSE", 39, "Fail"],
        [10, "Tara", "IT", 73, "Pass"]
    ]
    with csv_file.open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)

def run_etl(threshold=60):
    if not csv_file.exists():
        create_csv()
    with csv_file.open(newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))
    for row in records:
        row["ID"], row["Score"] = int(row["ID"]), float(row["Score"])
    cleaned = [row for row in records if row["Score"] >= threshold]
    scores = [row["Score"] for row in records]
    grouped = {}
    for row in records:
        grouped.setdefault(row["Branch"], []).append(row["Score"])
    print(f"Total records: {len(records)} | Filtered records (score >= {threshold}): {len(cleaned)}")
    print(f"Mean: {mean(scores):.2f} | Min: {min(scores):.2f} | Max: {max(scores):.2f}")
    print("Branch-wise count and mean:")
    for branch, values in grouped.items():
        print(f"{branch}: count={len(values)}, mean={mean(values):.2f}")

    with (folder / "students.json").open("w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)
    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.ElementTree(root).write(folder / "students.xml", encoding="utf-8", xml_declaration=True)

    html_rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in cleaned
    )
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Student ETL Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #bbb;padding:9px;text-align:left}}th{{background:#e8eef7}}</style></head>
<body><h1>Filtered Student Report</h1><p>Threshold: {threshold}</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>{html_rows}</table></body></html>"""
    (folder / "students.html").write_text(html, encoding="utf-8")
    print("Exported students.json, students.xml and students.html.")

if __name__ == "__main__":
    try:
        value = input("Minimum score threshold (default 60): ").strip()
        run_etl(float(value) if value else 60)
    except ValueError:
        print("Please enter a valid numeric threshold.")
