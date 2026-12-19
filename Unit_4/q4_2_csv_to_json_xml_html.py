# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 4 - File Handling & Introduction to NumPy
# Question    : 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

"""Creates students.csv, computes statistics, filters records above a
threshold and exports to JSON, XML and a styled HTML table."""

import csv
import json
import os
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
JSON_FILE = os.path.join(BASE, "students_filtered.json")
XML_FILE = os.path.join(BASE, "students_filtered.xml")
HTML_FILE = os.path.join(BASE, "students_report.html")

THRESHOLD = 60        # keep students scoring at least this much

RECORDS = [
    (1, "Aarav Sharma",   "CSE",  78, "Active"),
    (2, "Diya Patel",     "ECE",  91, "Active"),
    (3, "Rohan Verma",    "CSE",  54, "Active"),
    (4, "Isha Gupta",     "ME",   66, "Inactive"),
    (5, "Kabir Singh",    "ECE",  45, "Active"),
    (6, "Ananya Reddy",   "CSE",  88, "Active"),
    (7, "Vihaan Joshi",   "ME",   72, "Active"),
    (8, "Saanvi Nair",    "CE",   59, "Active"),
    (9, "Arjun Mehta",    "CE",   83, "Active"),
    (10, "Meera Iyer",    "ECE",  67, "Inactive"),
    (11, "Dev Kulkarni",  "ME",   38, "Active"),
    (12, "Tara Das",      "CSE",  95, "Active"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(RECORDS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return rows


def summary_stats(rows):
    scores = [r["Score"] for r in rows]
    groups = {}
    for r in rows:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    return {
        "overall": {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
                    "min": min(scores), "max": max(scores)},
        "by_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2), "min": min(v), "max": max(v)}
                      for b, v in sorted(groups.items())},
    }


def export_json(rows, stats):
    with open(JSON_FILE, "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "students": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(rows, stats):
    css = ("body{font-family:Arial,sans-serif;margin:30px;background:#f4f6fa}"
           "h1{color:#1f3a5f}table{border-collapse:collapse;width:100%;background:#fff}"
           "th{background:#1f3a5f;color:#fff;padding:10px;text-align:left}"
           "td{padding:9px;border-bottom:1px solid #dde}tr:nth-child(even){background:#f0f4fb}"
           ".inactive{color:#b33}.note{color:#555;margin:12px 0}")
    html = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>{css}</style></head><body>",
            "<h1>Student Score Report</h1>",
            f"<p class='note'>Records with Score &ge; {THRESHOLD}. Overall mean: {stats['overall']['mean']}, "
            f"min: {stats['overall']['min']}, max: {stats['overall']['max']}</p>",
            "<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
    for r in rows:
        cls = " class='inactive'" if r["Status"] == "Inactive" else ""
        html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                    f"<td>{r['Score']:.0f}</td><td{cls}>{r['Status']}</td></tr>")
    html.append("</table><h2>Branch Summary</h2><table><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>")
    for b, s in stats["by_branch"].items():
        html.append(f"<tr><td>{b}</td><td>{s['count']}</td><td>{s['mean']}</td><td>{s['min']:.0f}</td><td>{s['max']:.0f}</td></tr>")
    html.append("</table></body></html>")
    with open(HTML_FILE, "w") as f:
        f.write("\n".join(html))


def main():
    create_csv()
    rows = read_csv()
    stats = summary_stats(rows)

    print(f"Records read from CSV: {len(rows)}")
    print(f"Overall -> count {stats['overall']['count']}, mean {stats['overall']['mean']}, "
          f"min {stats['overall']['min']}, max {stats['overall']['max']}")
    print("\nPer-branch statistics:")
    for b, s in stats["by_branch"].items():
        print(f"  {b:<4} count={s['count']}  mean={s['mean']:<6} min={s['min']:.0f}  max={s['max']:.0f}")

    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\nRecords with Score >= {THRESHOLD}: {len(filtered)}")

    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)
    print("Exported: students_filtered.json, students_filtered.xml, students_report.html")


if __name__ == "__main__":
    main()
