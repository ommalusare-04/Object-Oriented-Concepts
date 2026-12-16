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

# 1 Line Graph
plt.plot(
    subject,
    sub_avg,
    color="blue",
    marker="*",
    linestyle="-",
    linewidth=2,
    markersize=8
)
plt.title("Subject wise avarage")
plt.xlabel("Subjects")
plt.ylabel("Avarage marks:")
plt.ylim(0,100)
plt.ylim(True)
plt.show()
