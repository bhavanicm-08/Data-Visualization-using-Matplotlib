import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DBMS", "ML", "AI"]
marks = [85, 78, 90, 88, 92]

# ------------ Bar Chart --------------------------
plt.figure()
plt.bar(subjects, marks, color='red')
plt.title("Student Marks - Bar Chart")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# ---------------- Line Graph --------------------------------
plt.figure()
plt.plot(subjects, marks, marker='o', color='yellow')
plt.title("Student Marks - Line Graph")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()