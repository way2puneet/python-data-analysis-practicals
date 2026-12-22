# patients is the DataFrame created in Program 7.1
print(patients.dropna())
print()
print(patients.dropna(axis=1))
print()
print(patients["sugar"].dropna())
