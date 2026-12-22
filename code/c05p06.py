# students is the DataFrame created in Program 5.5
print(students.sort_values(by="marks", ascending=False))
print()
print(students.sort_values(by=["course", "marks"],
                           ascending=[True, False]))
