# Student Data Analysis

A Python-based project that analyzes student data and explores the factors associated with academic performance.

## Dataset Overview
- Total records: 5,000 students
- Total columns: 10
- Missing values: 0
- Duplicate rows: 0

## Features
- Data loading and processing using Python's built-in libraries.
- Missing values and duplicate detection.
- Statistical analysis (Mean, Minimum, and Maximum).
- Student distributions by gender, major, and age.
- Pearson correlation analysis with Final CGPA.
- Identifying the Top 10 students.
- Classifying student academic performance.

## Python Compatibility
The same source code is compatible with:
- Python 2.7
- Python 3.x

The project uses Python standard libraries and does not require external packages.

## How to Run

Run with Python 3:

```bash
python student_analysis.py
```

Run with Python 2.7:

```bash
py -2.7 student_analysis.py
```

Make sure `Student_data.csv` is in the same directory as the Python file.

## Key Findings
- Average Final CGPA: 3.272
- Strongest correlation with Final CGPA: Previous GPA (0.8789)
- Attendance correlation: 0.3028
- Study hours correlation: 0.2309

## Performance Classification
Students are classified into four categories:
- Excellent
- Very Good
- Good
- Needs Improvement

*Note: Performance classification thresholds are predefined for this project and are not official academic standards.*
