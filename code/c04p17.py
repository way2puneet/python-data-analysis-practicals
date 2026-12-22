# students is the DataFrame created in Program 4.11
print(students[students["city"].isin(["Guntur", "Kakinada"])])
print(students[students["marks"].between(60, 85)])
print(students.loc[students["marks"] > 80, ["name", "marks"]])
