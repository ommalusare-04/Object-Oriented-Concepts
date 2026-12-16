
import numpy as np
import matplotlib.pyplot as plt

# Student names
students = np.array(["Charu", "Bharat", "Swara", "Ashish", "Rahan"])

# Student marks (Python, DSA, ADBMS, NT)
marks = np.array([
    [78, 85, 94, 82],
    [89, 35, 96, 79],
    [83, 65, 28, 69],
    [56, 38, 71, 63],
    [86, 69, 76, 89]
])

subject = ["Python", "DSA", "ADBMS", "NT"]

print(marks)
print(subject)

# Subject-wise average (column-wise)
sub_avg = marks.mean(axis=0)
print("Subject-wise average:", sub_avg)

# Student-wise average (row-wise)
stu_avg = marks.mean(axis=1)
print("Student-wise average:", stu_avg)

# Plot student-wise average
plt.bar(
    students,
    stu_avg,
    color=["blue", "green", "orange", "purple", "red"]
)

plt.title("Student-wise Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")

plt.show()
