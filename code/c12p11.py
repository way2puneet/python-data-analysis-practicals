import pandas as pd
import plotly.express as px

sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"] * 2,
    "branch": ["Vijayawada"] * 6 + ["Guntur"] * 6,
    "sales": [420, 455, 510, 480, 560, 605, 350, 372, 365, 410, 445, 470]})

fig = px.line(sales, x="month", y="sales", color="branch", markers=True,
              title="Monthly Sales of Two Branches",
              labels={"month": "Month", "sales": "Sales (₹ thousand)"})
fig.show()
