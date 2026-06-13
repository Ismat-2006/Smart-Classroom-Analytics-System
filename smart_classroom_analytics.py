import numpy as np
import time

print("=" * 60)
print("SMART CLASSROOM ANALYTICS SYSTEM")
print("=" * 60)

# Generate Data
np.random.seed(42)

student_ids = np.arange(1, 101)

maths = np.random.randint(35, 101, 100)
physics = np.random.randint(35, 101, 100)
chemistry = np.random.randint(35, 101, 100)

total = maths + physics + chemistry
average = total / 3

# Display First 10 Students
print("\nFIRST 10 STUDENT RECORDS\n")

for i in range(10):
    print(
        f"ID:{student_ids[i]} | Maths:{maths[i]} | Physics:{physics[i]} | Chemistry:{chemistry[i]} | Avg:{average[i]:.2f}"
    )

# Indexing
print("\nINDEXING EXAMPLES")
print("First Student Average:", average[0])
print("Last Student Average:", average[-1])

# Slicing
print("\nSLICING EXAMPLES")
print("First 10 Student Averages:")
print(average[:10])

# Statistical Analysis
print("\nSTATISTICAL ANALYSIS")

print("Class Average:", round(np.mean(average), 2))
print("Highest Average:", round(np.max(average), 2))
print("Lowest Average:", round(np.min(average), 2))
print("Median:", round(np.median(average), 2))
print("Standard Deviation:", round(np.std(average), 2))

# Grade Distribution
grade_a = np.sum(average >= 85)
grade_b = np.sum((average >= 70) & (average < 85))
grade_c = np.sum((average >= 50) & (average < 70))
grade_d = np.sum(average < 50)

print("\nGRADE DISTRIBUTION")
print("Grade A:", grade_a)
print("Grade B:", grade_b)
print("Grade C:", grade_c)
print("Grade D:", grade_d)

# Pass Percentage
passed = np.sum(average >= 40)
pass_percentage = (passed / len(average)) * 100

print("\nPASS PERCENTAGE")
print(f"{pass_percentage:.2f}%")

# Top 5 Students
print("\nTOP 5 STUDENTS")

top_indices = np.argsort(average)[-5:][::-1]

for rank, idx in enumerate(top_indices, start=1):
    print(
        f"Rank {rank} -> Student ID {student_ids[idx]} | Average {average[idx]:.2f}"
    )

# Weak Students
print("\nSTUDENTS NEEDING IMPROVEMENT")

weak_students = np.where(average < 50)[0]

for idx in weak_students:
    print(
        f"Student ID {student_ids[idx]} | Average {average[idx]:.2f}"
    )

# Axis-wise Operations
print("\nSUBJECT WISE AVERAGES")

marks_matrix = np.array([maths, physics, chemistry])

subjects = ["Maths", "Physics", "Chemistry"]

subject_avg = np.mean(marks_matrix, axis=1)

for i in range(3):
    print(f"{subjects[i]} Average: {subject_avg[i]:.2f}")

# Reshaping
print("\nRESHAPING")

sample = np.arange(1, 13)

reshaped = sample.reshape(3, 4)

print(reshaped)

# Broadcasting
print("\nBROADCASTING (+5 Grace Marks)")

grace = reshaped + 5

print(grace)

# Save Data
np.save("student_data.npy", average)

print("\nData Saved Successfully")

# Load Data
loaded = np.load("student_data.npy")

print("\nLoaded Data Preview")
print(loaded[:10])

# Performance Comparison
print("\nPERFORMANCE COMPARISON")

size = 1000000

python_list = list(range(size))

start = time.time()
[x * 2 for x in python_list]
python_time = time.time() - start

numpy_array = np.arange(size)

start = time.time()
numpy_array * 2
numpy_time = time.time() - start

print("Python List Time:", python_time)
print("NumPy Array Time:", numpy_time)

# Generate Report
with open("report.txt", "w") as file:
    file.write("SMART CLASSROOM ANALYTICS REPORT\n")
    file.write("=" * 50 + "\n")
    file.write(f"Class Average: {np.mean(average):.2f}\n")
    file.write(f"Highest Average: {np.max(average):.2f}\n")
    file.write(f"Lowest Average: {np.min(average):.2f}\n")
    file.write(f"Pass Percentage: {pass_percentage:.2f}%\n")
    file.write(f"Grade A Students: {grade_a}\n")
    file.write(f"Grade B Students: {grade_b}\n")
    file.write(f"Grade C Students: {grade_c}\n")
    file.write(f"Grade D Students: {grade_d}\n")

print("\nReport Generated Successfully")
