import numpy as np
import matplotlib.pyplot as plt

# student 
students=np.array(["Charu","Bharat","Swara","Ashish","Rahan"])

marks=np.array([
    [78,85,94,82],
    [89,35,96,79],
    [83,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])
subject=["Python","DSA","ADBMS","NT"]
print(marks)
print(subject)

# calculate subject wise average
sub_avg=marks.mean(axis=0)
print("Subject wise average:",sub_avg)

# calculate student wise average
stu_avg=marks.mean(axis=0)
print("Student wise average:",stu_avg)

# histogram
all_marks=marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distribution of students marks")
plt.xlabel("Marks")
plt.ylabel("frequency")
plt.show()