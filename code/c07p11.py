import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Divya", "Kiran"],
                         "city": ["Guntur", "Hyderabad", "Chennai",
                                  "Tirupati", "Mysuru"],
                         "grade": ["A", "O", "B", "A", "C"]})

state_of = {"Guntur": "Andhra Pradesh", "Tirupati": "Andhra Pradesh",
            "Hyderabad": "Telangana", "Chennai": "Tamil Nadu"}
grade_name = {"O": "Outstanding", "A": "Excellent", "B": "Good",
              "C": "Average"}

students["state"] = students["city"].map(state_of)
students["result"] = students["grade"].map(grade_name)
print(students)
