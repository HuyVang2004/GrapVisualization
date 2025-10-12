import dash
from dash import dcc, html, Input, Output
import networkx as nx
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

app = dash.Dash(__name__)

# ----------------------
# 1️⃣ TẠO DỮ LIỆU ĐỒ THỊ
# ----------------------
G = nx.balanced_tree(r=3, h=3)  # cây 3 cấp, 3 con mỗi nút
for n in G.nodes:
    G.nodes[n]["label"] = f"Node {n}"
    G.nodes[n]["group"] = ["A", "B", "C"][n % 3]
    G.nodes[n]["value"] = n

pos = nx.spring_layout(G, seed=42)

# ----------------------
# 2️⃣ HÀM VẼ FORCE-DIRECTED GRAPH
# ----------------------
def plot_graph(G, pos, highlight=None, focus_node=None):
    edge_x, edge_y = [], []
    for e in G.edges():
        x0, y0 = pos[e[0]]
        x1, y1 = pos[e[1]]
        edge_x += [x0, x1, None]
        edge_y += [y0, y1, None]
    edge_trace = go.Scatter(x=edge_x, y=edge_y,
                            line=dict(width=0.5, color="#888"),
                            hoverinfo='none',
                            mode='lines')

    node_x, node_y = zip(*[pos[n] for n in G.nodes()])
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=[G.nodes[n]['label'] for n in G.nodes()],
        textposition="top center",
        hoverinfo='text',
        marker=dict(
            color=[{'A': 'red', 'B': 'blue', 'C': 'green'}[G.nodes[n]['group']] for n in G.nodes()],
            size=[8 + G.nodes[n]['value'] % 10 for n in G.nodes()],
            opacity=0.9,
            line=dict(width=1, color='DarkSlateGrey')
        )
    )

    if highlight:
        idx = list(G.nodes()).index(highlight)
        node_trace.marker.color = ['gold' if i == idx else c for i, c in enumerate(node_trace.marker.color)]

    if focus_node is not None:
        # Fisheye-like focus: scale nodes by distance
        lengths = nx.single_source_shortest_path_length(G, focus_node, cutoff=3)
        new_sizes = []
        for n in G.nodes:
            d = lengths.get(n, 3)
            new_sizes.append(max(4, 20 - d * 5))
        node_trace.marker.size = new_sizes

    fig = go.Figure(data=[edge_trace, node_trace],
                    layout=go.Layout(
                        showlegend=False,
                        hovermode='closest',
                        margin=dict(b=0, l=0, r=0, t=0),
                        xaxis=dict(showgrid=False, zeroline=False),
                        yaxis=dict(showgrid=False, zeroline=False)
                    ))
    return fig

# ----------------------
# 3️⃣ TẠO TREEMAP & SUNBURST DỮA TRÊN G
# ----------------------
def to_hierarchy(G):
    edges = list(G.edges())
    df = pd.DataFrame(edges, columns=["parent", "child"])
    df['label'] = df['child'].apply(lambda n: G.nodes[n]['label'])
    return df

def plot_treemap(G):
    df = to_hierarchy(G)
    fig = px.treemap(df, path=["parent", "child"], values=[1]*len(df))
    return fig

def plot_sunburst(G):
    df = to_hierarchy(G)
    fig = px.sunburst(df, path=["parent", "child"], values=[1]*len(df))
    return fig

# ----------------------
# 4️⃣ GIAO DIỆN DASH
# ----------------------
app.layout = html.Div([
    html.H3("Advanced Graph Visualization Demo (Python only)"),
    html.Div([
        html.Label("Display mode:"),
        dcc.Dropdown(
            id='mode-select',
            options=[
                {'label': 'Graph', 'value': 'graph'},
                {'label': 'Treemap', 'value': 'treemap'},
                {'label': 'Sunburst', 'value': 'sunburst'}
            ],
            value='graph',
            clearable=False,
            style={'width': '200px'}
        ),
        html.Label("Focus node (fisheye):"),
        dcc.Input(id='focus-node', type='number', min=0, max=len(G.nodes)-1, value=None),
    ], style={'display': 'flex', 'gap': '20px', 'alignItems': 'center'}),

    dcc.Graph(id='graph-view', style={'height': '80vh'}),
])

# ----------------------
# 5️⃣ CALLBACKS
# ----------------------
@app.callback(
    Output('graph-view', 'figure'),
    Input('mode-select', 'value'),
    Input('focus-node', 'value'),
)
def update_view(mode, focus_node):
    if mode == 'graph':
        return plot_graph(G, pos, focus_node=focus_node)
    elif mode == 'treemap':
        return plot_treemap(G)
    elif mode == 'sunburst':
        return plot_sunburst(G)

# ----------------------
# 🚀 RUN APP
# ----------------------
if __name__ == '__main__':
    app.run(debug=True)