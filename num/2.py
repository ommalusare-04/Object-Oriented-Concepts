import numpy as np

# Student-wise marks (Maths, Science, English, Computer)
marks = np.array([
    [85, 78, 90, 88],
    [32, 45, 38, 55],
    [67, 72, 80, 75],
    [23, 30, 35, 28],
    [90, 95, 88, 92]
])

students = np.array(["Amit", "Rahul", "Priya", "Sneha", "Raj"])
# # Student-wise average
avg = marks.mean(axis=1)
# print("Student-wise average:", avg)


# # Failed subjects (marks below 40)
# failed = (marks < 40).sum(axis=1)
# print("Failed subjects:", failed)


# # Student-wise total
# total = marks.sum(axis=1)
# print("Student-wise total:", total)


# # Subject-wise average
# subject_avg = marks.mean(axis=0)
# print("Subject-wise average:", subject_avg)
# sub_avg=marks.mean(axis=0)
# print("subject average:",sub_avg)


# # student neee support
# sup=students[avg<50]
# print(sup)

# # Find the total marks obtained by each student
# total_marks=marks.sum(axis=1)
# print("total marks:",total_marks)

# # print total marks





# # Identify student scoring above 75 % average
# student_avg=marks.mean(axis=1)
# print("student avarage:",student_avg)
# top_student



# add grace marks without excedding 






