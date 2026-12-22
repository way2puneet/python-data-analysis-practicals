# students is the DataFrame created in Program 4.11
print(students.loc["R03"])
print(students.loc[["R01", "R04"]])
print(students.loc["R02":"R04", ["name", "marks"]])
print(students.loc[:, "degree":"fee"])
print("Marks of R05:", students.loc["R05", "marks"])
