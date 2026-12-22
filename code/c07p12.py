import pandas as pd

marks = pd.Series([92, 67, 45, 78, 30],
                  index=["Ravi", "Sita", "Arun", "Divya", "Kiran"])

def grade(m):
    if m >= 75:
        return "Distinction"
    elif m >= 40:
        return "Pass"
    else:
        return "Fail"

print(marks.map(grade))
print()
print(marks.map(lambda m: m + 5))
print()
print(marks.apply(grade))
