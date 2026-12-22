import plotly.graph_objects as go
from plotly.subplots import make_subplots

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [420, 455, 510, 480, 560, 605]
cities = ["Vijayawada", "Guntur", "Nellore", "Tirupati"]
city_sales = [605, 470, 390, 430]
categories = ["Groceries", "Clothing", "Electronics", "Stationery"]
category_sales = [540, 260, 380, 120]
customers = [150, 210, 180, 260, 300, 240]
daily_sales = [38, 52, 45, 66, 75, 58]

fig = make_subplots(rows=2, cols=2,
                    subplot_titles=("Monthly Sales", "Sales by City",
                                    "Sales by Category",
                                    "Customers and Daily Sales"),
                    specs=[[{"type": "xy"}, {"type": "xy"}],
                           [{"type": "domain"}, {"type": "xy"}]])
fig.add_trace(go.Scatter(x=months, y=sales, mode="lines+markers",
                         name="Monthly sales"), row=1, col=1)
fig.add_trace(go.Bar(x=cities, y=city_sales, name="City sales"),
              row=1, col=2)
fig.add_trace(go.Pie(labels=categories, values=category_sales,
                     textinfo="label+percent"), row=2, col=1)
fig.add_trace(go.Scatter(x=customers, y=daily_sales, mode="markers",
                         name="Daily sales"), row=2, col=2)
fig.update_layout(height=650, title_text="Sales Dashboard of a Store",
                  showlegend=False)
fig.show()
fig.write_html("dashboard.html")
