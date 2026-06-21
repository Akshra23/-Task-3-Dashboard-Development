import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Load Data ──────────────────────────────────────────────────────────────────
df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# ── App Initialisation ─────────────────────────────────────────────────────────
app = dash.Dash(__name__)
app.title = "Sales Analytics Dashboard"

# ── Color Palette ──────────────────────────────────────────────────────────────
COLORS = {
    "bg": "#0f172a",
    "card": "#1e293b",
    "accent": "#6366f1",
    "accent2": "#22d3ee",
    "accent3": "#f59e0b",
    "text": "#f1f5f9",
    "subtext": "#94a3b8",
    "border": "#334155",
}

CARD_STYLE = {
    "backgroundColor": COLORS["card"],
    "borderRadius": "12px",
    "padding": "20px",
    "border": f"1px solid {COLORS['border']}",
    "boxShadow": "0 4px 20px rgba(0,0,0,0.3)",
}

# ── KPI Helper ─────────────────────────────────────────────────────────────────
def kpi_card(title, value, color):
    return html.Div([
        html.P(title, style={"color": COLORS["subtext"], "fontSize": "13px",
                              "margin": "0 0 6px 0", "letterSpacing": "0.05em",
                              "textTransform": "uppercase"}),
        html.H2(value, style={"color": color, "margin": "0", "fontSize": "28px",
                               "fontWeight": "700"}),
    ], style={**CARD_STYLE, "flex": "1", "minWidth": "180px"})


# ── Layout ─────────────────────────────────────────────────────────────────────
app.layout = html.Div(style={
    "backgroundColor": COLORS["bg"],
    "minHeight": "100vh",
    "fontFamily": "'Segoe UI', sans-serif",
    "color": COLORS["text"],
    "padding": "30px 40px",
}, children=[

    # Header
    html.Div([
        html.H1("📊 Sales Analytics Dashboard",
                style={"margin": "0", "fontSize": "26px", "fontWeight": "700",
                       "color": COLORS["text"]}),
        html.P("CodTech IT Solutions Internship – Task 3 | Data: 2024",
               style={"margin": "4px 0 0 0", "color": COLORS["subtext"], "fontSize": "13px"}),
    ], style={"marginBottom": "28px"}),

    # Filters Row
    html.Div([
        html.Div([
            html.Label("Category", style={"color": COLORS["subtext"], "fontSize": "12px",
                                           "textTransform": "uppercase", "letterSpacing": "0.05em"}),
            dcc.Dropdown(
                id="category-filter",
                options=[{"label": "All", "value": "All"}] +
                        [{"label": c, "value": c} for c in sorted(df["Category"].unique())],
                value="All",
                clearable=False,
                style={"backgroundColor": COLORS["card"], "color": "#000", "borderRadius": "8px"},
            ),
        ], style={"flex": "1", "minWidth": "160px"}),

        html.Div([
            html.Label("Region", style={"color": COLORS["subtext"], "fontSize": "12px",
                                         "textTransform": "uppercase", "letterSpacing": "0.05em"}),
            dcc.Dropdown(
                id="region-filter",
                options=[{"label": "All", "value": "All"}] +
                        [{"label": r, "value": r} for r in sorted(df["Region"].unique())],
                value="All",
                clearable=False,
                style={"backgroundColor": COLORS["card"], "color": "#000", "borderRadius": "8px"},
            ),
        ], style={"flex": "1", "minWidth": "160px"}),

        html.Div([
            html.Label("Date Range", style={"color": COLORS["subtext"], "fontSize": "12px",
                                             "textTransform": "uppercase", "letterSpacing": "0.05em"}),
            dcc.DatePickerRange(
                id="date-filter",
                min_date_allowed=df["Date"].min(),
                max_date_allowed=df["Date"].max(),
                start_date=df["Date"].min(),
                end_date=df["Date"].max(),
                style={"borderRadius": "8px"},
            ),
        ], style={"flex": "2", "minWidth": "280px"}),
    ], style={"display": "flex", "gap": "20px", "flexWrap": "wrap",
              "marginBottom": "24px", "alignItems": "flex-end"}),

    # KPI Row
    html.Div(id="kpi-row",
             style={"display": "flex", "gap": "16px", "flexWrap": "wrap", "marginBottom": "24px"}),

    # Charts Row 1
    html.Div([
        html.Div([dcc.Graph(id="sales-trend")], style={**CARD_STYLE, "flex": "2", "minWidth": "320px"}),
        html.Div([dcc.Graph(id="category-bar")], style={**CARD_STYLE, "flex": "1", "minWidth": "260px"}),
    ], style={"display": "flex", "gap": "20px", "flexWrap": "wrap", "marginBottom": "20px"}),

    # Charts Row 2
    html.Div([
        html.Div([dcc.Graph(id="region-pie")], style={**CARD_STYLE, "flex": "1", "minWidth": "260px"}),
        html.Div([dcc.Graph(id="profit-scatter")], style={**CARD_STYLE, "flex": "2", "minWidth": "320px"}),
    ], style={"display": "flex", "gap": "20px", "flexWrap": "wrap", "marginBottom": "20px"}),

    # Top Products Table
    html.Div([
        html.H3("🏆 Top 10 Products by Sales",
                style={"margin": "0 0 16px 0", "fontSize": "15px", "color": COLORS["text"]}),
        html.Div(id="top-products-table"),
    ], style={**CARD_STYLE, "marginBottom": "20px"}),

    html.P("Built with Python Dash & Plotly  |  CodTech Data Analytics Internship – Task 3",
           style={"textAlign": "center", "color": COLORS["subtext"], "fontSize": "12px", "marginTop": "10px"}),
])


# ── Callback ───────────────────────────────────────────────────────────────────
@app.callback(
    [Output("kpi-row", "children"),
     Output("sales-trend", "figure"),
     Output("category-bar", "figure"),
     Output("region-pie", "figure"),
     Output("profit-scatter", "figure"),
     Output("top-products-table", "children")],
    [Input("category-filter", "value"),
     Input("region-filter", "value"),
     Input("date-filter", "start_date"),
     Input("date-filter", "end_date")],
)
def update_dashboard(category, region, start_date, end_date):
    filtered = df.copy()

    if category != "All":
        filtered = filtered[filtered["Category"] == category]
    if region != "All":
        filtered = filtered[filtered["Region"] == region]
    filtered = filtered[(filtered["Date"] >= start_date) & (filtered["Date"] <= end_date)]

    # ── KPIs ──────────────────────────────────────────────────────────────────
    total_sales   = f"₹{filtered['Sales'].sum():,.0f}"
    total_profit  = f"₹{filtered['Profit'].sum():,.0f}"
    total_orders  = str(len(filtered))
    avg_discount  = f"{filtered['Discount'].mean()*100:.1f}%"

    kpis = [
        kpi_card("Total Sales",   total_sales,   COLORS["accent"]),
        kpi_card("Total Profit",  total_profit,  COLORS["accent2"]),
        kpi_card("Total Orders",  total_orders,  COLORS["accent3"]),
        kpi_card("Avg Discount",  avg_discount,  "#f87171"),
    ]

    PLOT_CFG = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLORS["text"], size=12),
        margin=dict(l=40, r=20, t=40, b=40),
    )

    # ── Sales Trend ───────────────────────────────────────────────────────────
    trend_df = filtered.groupby("Month")["Sales"].sum().reset_index()
    fig_trend = px.line(trend_df, x="Month", y="Sales",
                        title="Monthly Sales Trend",
                        markers=True,
                        color_discrete_sequence=[COLORS["accent"]])
    fig_trend.update_layout(**PLOT_CFG)
    fig_trend.update_xaxes(gridcolor=COLORS["border"], tickangle=45)
    fig_trend.update_yaxes(gridcolor=COLORS["border"])

    # ── Category Bar ─────────────────────────────────────────────────────────
    cat_df = filtered.groupby("Category")[["Sales", "Profit"]].sum().reset_index()
    fig_cat = px.bar(cat_df, x="Category", y="Sales",
                     title="Sales by Category",
                     color="Category",
                     color_discrete_sequence=px.colors.qualitative.Bold)
    fig_cat.update_layout(**PLOT_CFG, showlegend=False)
    fig_cat.update_xaxes(gridcolor=COLORS["border"])
    fig_cat.update_yaxes(gridcolor=COLORS["border"])

    # ── Region Pie ────────────────────────────────────────────────────────────
    reg_df = filtered.groupby("Region")["Sales"].sum().reset_index()
    fig_pie = px.pie(reg_df, names="Region", values="Sales",
                     title="Sales by Region",
                     hole=0.45,
                     color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_pie.update_layout(**PLOT_CFG)

    # ── Profit Scatter ────────────────────────────────────────────────────────
    fig_scatter = px.scatter(filtered, x="Sales", y="Profit",
                             color="Category", size="Quantity",
                             hover_data=["Product", "Region"],
                             title="Sales vs Profit (bubble = Quantity)",
                             color_discrete_sequence=px.colors.qualitative.Bold)
    fig_scatter.update_layout(**PLOT_CFG)
    fig_scatter.update_xaxes(gridcolor=COLORS["border"])
    fig_scatter.update_yaxes(gridcolor=COLORS["border"])

    # ── Top Products Table ────────────────────────────────────────────────────
    top_df = (filtered.groupby("Product")["Sales"]
              .sum().reset_index()
              .sort_values("Sales", ascending=False)
              .head(10))

    header_style = {"backgroundColor": COLORS["accent"], "color": "#fff",
                    "padding": "10px 14px", "fontSize": "13px", "textAlign": "left"}
    cell_style   = {"padding": "9px 14px", "borderBottom": f"1px solid {COLORS['border']}",
                    "fontSize": "13px", "color": COLORS["text"]}
    row_hover    = {"backgroundColor": "#273549"}

    rows = []
    for i, (_, row) in enumerate(top_df.iterrows()):
        bg = COLORS["card"] if i % 2 == 0 else "#16213e"
        rows.append(html.Tr([
            html.Td(str(i + 1), style={**cell_style, "backgroundColor": bg, "fontWeight": "600"}),
            html.Td(row["Product"], style={**cell_style, "backgroundColor": bg}),
            html.Td(f"₹{row['Sales']:,.0f}", style={**cell_style, "backgroundColor": bg,
                                                      "color": COLORS["accent2"]}),
        ]))

    table = html.Table([
        html.Thead(html.Tr([
            html.Th("#",       style=header_style),
            html.Th("Product", style=header_style),
            html.Th("Sales",   style=header_style),
        ])),
        html.Tbody(rows),
    ], style={"width": "100%", "borderCollapse": "collapse"})

    return kpis, fig_trend, fig_cat, fig_pie, fig_scatter, table


# ── Run ────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
