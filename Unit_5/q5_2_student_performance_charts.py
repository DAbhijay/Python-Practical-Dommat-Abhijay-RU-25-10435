# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question    : 5.2 - Multi-Chart Student Performance Report

"""Computes averages, totals and grades for 24 students and saves a bar chart,
a pie chart and a histogram as high-DPI PNG files."""

import os

import matplotlib
matplotlib.use("Agg")                     # save to file without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

names = ["Aarav", "Diya", "Rohan", "Isha", "Kabir", "Ananya", "Vihaan", "Saanvi", "Arjun", "Meera",
         "Dev", "Tara", "Aditya", "Riya", "Karan", "Neha", "Yash", "Pooja", "Nikhil", "Sneha",
         "Harsh", "Kavya", "Manav", "Simran"]

rng = np.random.default_rng(11)
ability = rng.normal(66, 17, size=(len(names), 1))                 # each student's general ability
marks = np.clip((ability + rng.normal(0, 8, size=(len(names), len(SUBJECTS)))).round(), 15, 100).astype(int)
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", names)

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)


def grade(p):
    if p >= 85:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 55:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "student_marks.csv"), index=False)

averages = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna().astype(int)

print(df.to_string(index=False))
print("\nSubject averages:")
print(averages.to_string())
print("\nGrade distribution:")
print(grade_counts.to_string())

plt.style.use("seaborn-v0_8-whitegrid")

# (a) Bar chart ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5.5))
colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black", label="Average marks")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() - 6, f"{bar.get_height():.1f}",
            ha="center", fontweight="bold", color="white", fontsize=13)
ax.axhline(averages.mean(), color="red", linestyle="--", label=f"Overall average ({averages.mean():.1f})")
ax.set_title("Average Marks per Subject", fontsize=15, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average marks (out of 100)")
ax.set_ylim(0, 100)
ax.grid(axis="x", visible=False)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend(loc="upper right")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart_subject_averages.png"), dpi=300)
plt.close(fig)

# (b) Pie chart ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 6.5))
pie_colors = {"A": "#2ca02c", "B": "#1f77b4", "C": "#ffbb33", "D": "#ff7f0e", "F": "#d62728"}
explode = [0.12 if i == grade_counts.values.argmax() else 0 for i in range(len(grade_counts))]   # explode the top (largest) slice
ax.pie(grade_counts.values, labels=[f"Grade {g}" for g in grade_counts.index], explode=explode,
       autopct="%1.1f%%", startangle=90, shadow=True, colors=[pie_colors[g] for g in grade_counts.index],
       wedgeprops={"edgecolor": "white"})
ax.set_title("Grade Distribution (%)", fontsize=15, fontweight="bold")
ax.legend([f"{g}: {c} students" for g, c in grade_counts.items()], title="Grades", loc="center left", bbox_to_anchor=(1.0, 0.5))
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart_grade_distribution.png"), dpi=300)
plt.close(fig)

# (c) Histogram ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5.5))
ax.hist(df["Percentage"], bins=8, color="#4c72b0", edgecolor="black", alpha=0.85, label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", linewidth=2,
           label=f"Mean ({df['Percentage'].mean():.1f}%)")
ax.set_title("Distribution of Overall Percentages", fontsize=15, fontweight="bold")
ax.set_xlabel("Overall percentage")
ax.set_ylabel("Number of students")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram_percentages.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_chart_subject_averages.png, pie_chart_grade_distribution.png, histogram_percentages.png")
