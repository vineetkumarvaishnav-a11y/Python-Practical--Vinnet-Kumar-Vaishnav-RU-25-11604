# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent
csv_path = folder / "student_marks.csv"
subjects = ["Python", "Java", "DBMS", "Maths", "English"]

def create_data():
    names = ["Aarav", "Meera", "Kabir", "Diya", "Ishaan", "Anaya", "Rohan", "Sara",
             "Vivaan", "Tara", "Arjun", "Ira", "Reyansh", "Myra", "Advik", "Kiara",
             "Krish", "Aditi", "Neil", "Pari", "Dev", "Riya"]
    rows = []
    for i, name in enumerate(names):
        marks = [62 + (i*7+j*9) % 39 for j in range(5)]
        rows.append([name] + marks)
    pd.DataFrame(rows, columns=["Name"] + subjects).to_csv(csv_path, index=False)

def main():
    if not csv_path.exists():
        create_data()
    df = pd.read_csv(csv_path)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
    def grade(p):
        if p >= 90: return "A"
        if p >= 80: return "B"
        if p >= 70: return "C"
        if p >= 60: return "D"
        return "F"
    df["Grade"] = df["Percentage"].apply(grade)
    print("--- STUDENT PERFORMANCE ---")
    print(df.to_string(index=False))
    averages = df[subjects].mean()
    grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

    plt.figure(figsize=(9, 5))
    bars = plt.bar(subjects, averages, label="Average marks")
    plt.bar_label(bars, fmt="%.1f")
    plt.title("Average Marks by Subject")
    plt.ylabel("Average marks (out of 100)")
    plt.ylim(0, 110)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(folder / "subject_averages.png", dpi=300)
    plt.close()

    plt.figure(figsize=(7, 6))
    explode = [0.12 if grade == grade_counts.idxmax() else 0 for grade in grade_counts.index]
    plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
            explode=explode, startangle=90)
    plt.title("Grade Distribution")
    plt.legend(title="Grades")
    plt.tight_layout()
    plt.savefig(folder / "grade_distribution.png", dpi=300)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    plt.title("Distribution of Overall Percentages")
    plt.xlabel("Percentage")
    plt.ylabel("Number of students")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(folder / "percentage_histogram.png", dpi=300)
    plt.close()
    print("\nSubject averages:\n", averages)
    print("\nGrade distribution:\n", grade_counts)
    print("\nSaved three high-resolution charts in the Unit_5 folder.")

if __name__ == "__main__":
    main()
