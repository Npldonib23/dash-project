import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

df = pd.read_csv("data/output.csv")
df["Date"] = pd.to_datetime(df["Date"])

app = Dash(__name__)

regions = df["Region"].unique()

app.layout = html.Div([
    html.H1("Soul Foods Dashboard"),

    dcc.Dropdown(
        options=[{"label": r, "value": r} for r in regions] + [{"label": "All", "value": "All"}],
        value="All",
        id="region"
    ),

    dcc.Graph(id="graph")
])

@app.callback(
    Output("graph", "figure"),
    Input("region", "value")
)
def update(region):
    data = df.copy()

    if region != "All":
        data = data[data["Region"] == region]

    grouped = data.groupby("Date")["Sales"].sum().reset_index()

    return px.line(grouped, x="Date", y="Sales")

if __name__ == "__main__":
    app.run(debug=True)