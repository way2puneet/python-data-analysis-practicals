# patients is the DataFrame created in Program 7.1
print(patients.fillna({"age": 0, "city": "Unknown", "sugar": 100}))
print()

age_mean = patients["age"].mean()
sugar_median = patients["sugar"].median()
city_mode = patients["city"].mode()[0]
print("Mean age:", age_mean)
print("Median sugar:", sugar_median)
print("Most common city:", city_mode)
print()

filled = patients.fillna({"age": age_mean, "sugar": sugar_median,
                          "city": city_mode})
print(filled)
