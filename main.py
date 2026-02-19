from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import pandas as pd

app = Dash(__name__) #inicialização do app

df_vendas = pd.read_excel('Vendas.xlsx')

#criação do gráfico
fig = px.bar(df_vendas, x="Produto", y="Quantidade", color="ID Loja", barmode="group")
opcoes = list(df_vendas["ID Loja"].unique())
opcoes.append("Todas as Lojas")

app.layout = html.Div(children=[
    html.H1(children='Faturamento das Lojas'),
    html.H2(children='Gráfico com o faturamento de todos os produtos separados por loja'),

    html.Div(children='''
        Obs.: Esse gráfico mostra a quantidade de produtos vendidos, não o faturamento.
    '''),

    html.Div(id="texto"),

    dcc.Dropdown(opcoes, value="Todas as Lojas", id='lista_lojas'),

    dcc.Graph(
        id='grafico_quantidade_vendas',
        figure=fig
    )
])

# call back
@app.callback(
    Output('grafico_quantidade_vendas', 'figure'),
    Input('lista_lojas', 'value')
)
def update_output(value):
    if value == "Todas as Lojas":
        fig = px.bar(df_vendas, x="Produto", y="Quantidade", color="ID Loja", barmode="group")
    else:
        tabela_filtrada = df_vendas[df_vendas["ID Loja"]==value]
        fig = px.bar(tabela_filtrada, x="Produto", y="Quantidade", color="ID Loja", barmode="group")
    return fig

if __name__ == '__main__':
    app.run(debug=True)