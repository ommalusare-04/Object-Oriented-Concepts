import matplotlib.pyplot as plt
import numpy as np

# Data setup
students = np.array(["Charu", "Bharat", "Swara", "Ashish", "Rahan"])
marks = np.array([
    [78,85,94,82],
    [89,35,96,79],
    [83,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])
subject = ["Python", "DSA", "ADBMS", "NT"]

print(marks)
print(subject)

# Calculate subject-wise average (down the columns -> axis=0)
sub_avg = marks.mean(axis=0)
print("Subject wise average:", sub_avg)

# Calculate student-wise average (across the rows -> axis=1)
stu_avg = marks.mean(axis=1)
print("Student wise average:", stu_avg)

# Scatter plot (using the first 4 students to match the 4 subjects)
plt.scatter(sub_avg, stu_avg[:4], color="orange", s=100)

plt.title("Scatter plot demo")
plt.xlabel("Subject average")
plt.ylabel("Student average marks")
plt.grid(True)
plt.show()


# Sratter plot 2
study_hrs=np.array([1,2,3,4,5,6,7])
stud_marks=np.array([40,78,])
plt.scatter(study_hrs,stud_marks,color="green")
plt.

