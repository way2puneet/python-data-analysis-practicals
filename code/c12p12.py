import pandas as pd
import plotly.express as px

students = pd.DataFrame({
    "name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran",
             "Lakshmi", "Anil", "Divya", "Suresh", "Priya"],
    "gender": ["Male", "Female", "Male", "Female", "Male",
               "Female", "Male", "Female", "Male", "Female"],
    "hours": [5, 12, 8, 15, 3, 10, 18, 7, 14, 20],
    "marks": [42, 68, 55, 74, 35, 61, 82, 50, 70, 88]})

fig = px.scatter(students, x="hours", y="marks", color="gender",
                 hover_data=["name"], title="Study Hours and Marks",
                 labels={"hours": "Study hours per week", "marks": "Marks"})
fig.show()
