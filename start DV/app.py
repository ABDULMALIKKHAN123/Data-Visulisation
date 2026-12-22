from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px
import pandas as pd, numpy as np

rng = np.random.default_rng(42)
months = pd.date_range("2025-01-01", periods=24, freq="MS")
df = pd.DataFrame({"date": np.tile(months, 4),
                   "region": np.repeat(["North", "South", "East", "West"], 24)})
df["revenue"] = (120 + np.tile(np.arange(24) * 4, 4) + rng.normal(0, 10, len(df))).round(1)
df["profit"] = (df.revenue * .22 + rng.normal(0, 4, len(df))).round(1)

fig = px.scatter(df, x="revenue", y="profit", color="region",
                 title="Click any point to see its details")

app = Dash(__name__)
app.layout = html.Div(style={"maxWidth": 800, "margin": "auto"}, children=[
    html.H3("Revenue versus Profit"),
    dcc.Graph(id="g", figure=fig),
    html.H4("Selected point"),
    html.Pre(id="details", children="Click a point"),
])

@callback(Output("details", "children"), Input("g", "clickData"))
def show_click(data):
    if data is None:
        return "Click a point"
    p = data["points"][0]
    return f"Region: {p['curveNumber']}\nRevenue: {p['x']}\nProfit: {p['y']}"

if __name__ == "__main__":
    app.run(debug=True)