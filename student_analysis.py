
from __future__ import print_function

import sys
import csv
import math
from collections import Counter

# ==================================
# 1. Load Dataset
# ==================================

if sys.version_info[0] < 3:
    file = open("Student_data.csv", "rb")
else:
    file = open("Student_data.csv", "r", encoding="utf-8-sig", newline="")

reader = csv.DictReader(file)
students = list(reader)
columns = reader.fieldnames
file.close()

numeric_columns = [
    "Age",
    "Attendance_Pct",
    "Study_Hours_Per_Day",
    "Previous_GPA",
    "Sleep_Hours",
    "Social_Hours_Week",
    "Final_CGPA"
]

# ==================================
# 2. Convert Numeric Values
# ==================================

for student in students:
    for column in numeric_columns:
        value = student[column].strip()

        if value == "":
            student[column] = float("nan")
        else:
            student[column] = float(value)

print("\nSTUDENT DATA ANALYSIS")
print("=====================")
print("Total Students:", len(students))
print("Total Columns:", len(columns))

# ==================================
# 3. Missing Values
# ==================================

print("\nMissing Values:")

for column in columns:
    missing = 0

    for student in students:
        value = student[column]

        if value == "" or (
            isinstance(value, float) and math.isnan(value)
        ):
            missing += 1

    print(column, ":", missing)

# ==================================
# 4. Duplicate Rows
# ==================================

rows_seen = set()
duplicates = 0

for student in students:
    row = tuple(str(student[c]) for c in columns)

    if row in rows_seen:
        duplicates += 1

    rows_seen.add(row)

print("\nDuplicate Rows:", duplicates)

# ==================================
# 5. Statistical Summary
# ==================================

print("\nStatistical Summary:")

for column in numeric_columns:
    values = [
        student[column]
        for student in students
        if not math.isnan(student[column])
    ]

    if values:
        mean = sum(values) / len(values)

        print(
            column,
            "Mean:", round(mean, 3),
            "Min:", min(values),
            "Max:", max(values)
        )

# ==================================
# 6. Categorical Distributions
# ==================================

for column in ["Gender", "Major", "Age"]:

    print("\n" + column + " Distribution:")

    values = [
        str(student[column])
        for student in students
        if not (
            isinstance(student[column], float)
            and math.isnan(student[column])
        )
    ]

    counts = Counter(values)

    for key in sorted(counts):
        print(key, ":", counts[key])

# ==================================
# 7. Correlation Analysis
# ==================================

def correlation(x, y):

    mean_x = sum(x) / len(x)
    mean_y = sum(y) / len(y)

    numerator = sum(
        (a - mean_x) * (b - mean_y)
        for a, b in zip(x, y)
    )

    denominator = math.sqrt(
        sum((a - mean_x) ** 2 for a in x) *
        sum((b - mean_y) ** 2 for b in y)
    )

    if denominator == 0:
        return 0

    return numerator / denominator


print("\nCorrelation with Final CGPA:")

for column in numeric_columns:
    pairs = [
        (student[column], student["Final_CGPA"])
        for student in students
        if not math.isnan(student[column])
        and not math.isnan(student["Final_CGPA"])
    ]

    x = [pair[0] for pair in pairs]
    y = [pair[1] for pair in pairs]

    if len(x) > 1:
        print(column, ":", round(correlation(x, y), 4))

# ==================================
# 8. Top 10 Students
# ==================================

print("\nTop 10 Students:")

ranked = sorted(
    [
        student for student in students
        if not math.isnan(student["Final_CGPA"])
    ],
    key=lambda student: student["Final_CGPA"],
    reverse=True
)

for student in ranked[:10]:
    print(
        student["Student_ID"],
        student["Major"],
        student["Final_CGPA"]
    )

# ==================================
# 9. Performance Classification
# ==================================

def classify_grade(gpa):

    if gpa >= 3.5:
        return "Excellent"

    elif gpa >= 3.0:
        return "Very Good"

    elif gpa >= 2.0:
        return "Good"

    else:
        return "Needs Improvement"


print("\nStudent Performance:")

performance = Counter(
    classify_grade(student["Final_CGPA"])
    for student in students
    if not math.isnan(student["Final_CGPA"])
)

for category in sorted(performance):
    print(category, ":", performance[category])

print("\nAnalysis completed successfully.")
