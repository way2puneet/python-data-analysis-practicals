# students is the DataFrame created in Program 4.11
print(students[(students["degree"] == "BSc") & (students["marks"] >= 60)])
print(students[(students["marks"] > 85) | (students["fee"] < 35000)])
print(students[~(students["city"] == "Visakhapatnam")])
