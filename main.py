import numpy as np
marks=np.array([
    [30,10,29],
    [29,98,23],
    [19,39,58]
])
print("Shape:", marks.shape)
print("First student marks:", marks[0])
print("Math marks of all students:", marks[:, 0])
print("Overall average:", np.mean(marks))
print("Average per student:", np.mean(marks, axis=1))
print("Average per subject:", np.mean(marks, axis=0))
print("Highest marks:", np.max(marks))
print("Lowest marks:", np.min(marks))
print("Total marks:", np.sum(marks, axis=1))
total=np.sum(marks,axis=1)
print("Topper is student:", (np.argmax(total))+ 1)
bonus = marks + 5
print("Marks after bonus:\n", bonus)
result = marks >= 40
print("Pass/Fail:\n", result)