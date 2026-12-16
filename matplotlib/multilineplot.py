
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

# Multiline Plot
plt.plot(subject, marks[0], marker="o", label="Charu")
plt.plot(subject, marks[1], marker="s", label="Bharat")
plt.plot(subject, marks[2], marker="^", label="Swara")
plt.plot(subject, marks[3], marker="D", label="Ashish")
plt.plot(subject, marks[4], marker="*", label="Rahan")

# Chart title and labels
plt.title("Subject Wise Performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")

# Additional settings
plt.legend()
plt.grid(True)
plt.ylim(0, 100)

plt.show()
