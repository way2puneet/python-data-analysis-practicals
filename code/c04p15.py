# students is the DataFrame created in Program 4.11
mask = students["marks"] > 80
print(mask)
print(students[mask])
print(students[students["city"] == "Visakhapatnam"])
