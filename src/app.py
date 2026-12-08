from dash import Dash, html, dcc
import plotly.express as px

app = Dash(__name__)
app.title = "Neonatal Analytics"

# Dados iniciais para testar a interface
fig = px.bar(
    x=["Com sepse", "Sem sepse"],
    y=[365, 1675],
    color=["Com sepse", "Sem sepse"],
    color_discrete_sequence=["#7951B5", "#DCC9F2"],
    labels={"x": "Classificação", "y": "Quantidade"}
)

fig.update_layout(
    showlegend=False,
    plot_bgcolor="white",
    paper_bgcolor="white",
    font_color="#503279"
)

app.layout = html.Div([
    html.H1("Neonatal Analytics"),
    html.P("Dashboard de análise de sepse neonatal"),

    html.Div([
        html.Div([
            html.H3("Registros válidos"),
            html.H2("2.040")
        ]),
        html.Div([
            html.H3("Casos de sepse"),
            html.H2("365")
        ]),
        html.Div([
            html.H3("Prevalência"),
            html.H2("17,9%")
        ])
    ], style={
        "display": "flex",
        "justifyContent": "space-around",
        "backgroundColor": "#E8DDF6",
        "borderRadius": "12px",
        "padding": "20px"
    }),

    html.H2("Distribuição dos casos"),
    dcc.Graph(figure=fig)

], style={
    "backgroundColor": "#F7F4FB",
    "color": "#503279",
    "fontFamily": "Arial",
    "padding": "30px",
    "minHeight": "100vh"
})

if __name__ == "__main__":
    app.run(debug=True)