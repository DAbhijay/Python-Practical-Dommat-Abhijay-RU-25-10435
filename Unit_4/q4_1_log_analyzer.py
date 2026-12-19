# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 4 - File Handling & Introduction to NumPy
# Question    : 4.1 - Multi-File Log Analyzer & Report Generator

"""Generates server.log, analyses it, writes report.txt and appends to audit.txt
using the with statement and the w / r / a file modes."""

import os
import random
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed successfully",
             "Scheduled backup completed", "Service started on port 8080"],
    "WARNING": ["Disk usage above 80 percent", "Slow database query detected",
                "High memory usage detected", "Retrying failed connection"],
    "ERROR": ["Database connection failed", "Timeout while calling payment service",
              "Null pointer in request handler", "Disk write failed"],
}


def generate_log(path, lines=30):
    """Mode 'w': create a sample server log."""
    random.seed(42)
    when = datetime(2026, 12, 1, 9, 0, 0)
    weights = ["INFO"] * 6 + ["WARNING"] * 3 + ["ERROR"] * 2
    with open(path, "w") as f:
        for _ in range(lines):
            when += timedelta(minutes=random.randint(1, 15), seconds=random.randint(0, 59))
            level = random.choice(weights)
            f.write(f"{when:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyse_log(path):
    """Mode 'r': count lines, words, characters, severity levels and word frequency."""
    total_lines = total_words = total_chars = 0
    levels = Counter()
    word_freq = Counter()
    with open(path, "r") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            words = line.split()
            total_words += len(words)
            date, time, level, *message = words      # unpacking: timestamp(2) + level + message
            levels[level] += 1
            for w in message:
                word_freq[w.lower().strip(".,")] += 1
    return total_lines, total_words, total_chars, levels, word_freq


def write_report(path, stats):
    """Mode 'w': formatted report."""
    lines, words, chars, levels, freq = stats
    with open(path, "w") as f:
        f.write("=" * 44 + "\n")
        f.write(f"{'SERVER LOG ANALYSIS REPORT':^44}\n")
        f.write("=" * 44 + "\n")
        f.write(f"Source file      : server.log\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<10}: {levels.get(lvl, 0):>3}  ({levels.get(lvl, 0) / lines * 100:5.1f}%)\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (word, count) in enumerate(freq.most_common(5), 1):
            f.write(f"  {rank}. {word:<15}{count:>3}\n")
        f.write("=" * 44 + "\n")


def append_audit(path):
    """Mode 'a': add one line per run without erasing previous runs."""
    with open(path, "a") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - log analysis executed successfully\n")


def main():
    generate_log(LOG_FILE)
    stats = analyse_log(LOG_FILE)
    write_report(REPORT_FILE, stats)
    append_audit(AUDIT_FILE)

    with open(REPORT_FILE, "r") as f:
        print(f.read())
    print("Files created/updated: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
