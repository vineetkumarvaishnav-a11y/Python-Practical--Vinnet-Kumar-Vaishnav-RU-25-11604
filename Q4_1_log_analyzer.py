# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path

folder = Path(__file__).resolve().parent
log_path = folder / "server.log"
report_path = folder / "report.txt"
audit_path = folder / "audit.txt"

def create_sample_log():
    entries = [
        "INFO Server started successfully",
        "INFO User login successful",
        "WARNING High memory usage detected",
        "ERROR Database connection failed",
        "INFO Request processed",
        "INFO User logout successful",
        "WARNING Disk space running low",
        "INFO Backup started",
        "ERROR Backup process failed",
        "INFO Backup restarted",
        "INFO Request processed",
        "WARNING High CPU usage detected",
        "INFO User login successful",
        "ERROR Invalid database response",
        "INFO Cache refreshed",
        "INFO Request processed",
        "WARNING Slow response time",
        "INFO Server health check passed",
        "ERROR Service unavailable",
        "INFO Server recovered",
        "INFO User login successful",
        "WARNING Memory usage elevated"
    ]
    with log_path.open("w", encoding="utf-8") as file:
        for index, message in enumerate(entries, start=1):
            file.write(f"2026-12-{(index % 20) + 1:02d} 10:{index:02d}:00 {message}\n")

def analyze():
    if not log_path.exists():
        create_sample_log()
    with log_path.open("r", encoding="utf-8") as file:
        lines = file.readlines()
    severity = Counter()
    words = Counter()
    for line in lines:
        for level in ("INFO", "WARNING", "ERROR"):
            if f" {level} " in line:
                severity[level] += 1
                break
        words.update(word.strip(".,:;!?").lower() for word in line.split())
    total_words = sum(len(line.split()) for line in lines)
    total_chars = sum(len(line) for line in lines)
    top_words = [(word, count) for word, count in words.most_common()
                 if word not in {"info", "warning", "error"}][:5]
    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words: {total_words}",
        f"Total characters: {total_chars}",
        f"INFO: {severity['INFO']}",
        f"WARNING: {severity['WARNING']}",
        f"ERROR: {severity['ERROR']}",
        "",
        "Top 5 frequent words:"
    ]
    report += [f"{word}: {count}" for word, count in top_words]
    with report_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(report))
    with audit_path.open("a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report))
    print(f"\nSaved report to {report_path.name} and execution record to {audit_path.name}.")

if __name__ == "__main__":
    analyze()
