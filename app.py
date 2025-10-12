from utils.graph_processor import InteractionProcessor
from utils.data_manager import GraphDataManager
from utils.converter_graph import GraphConverter
import dash
from dash import dcc, html, Input, Output, State, callback_context
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import networkx as nx


app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

# Khởi tạo các managers
graph_manager = GraphDataManager()
converter = GraphConverter()
interaction_processor = InteractionProcessor()

# Tạo đồ thị mẫu ban đầu
graph_manager.create_sample_hierarchical_graph(depth=3, branching=3)

# Layout của ứng dụng
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("Graph Visualization System", className="text-center mb-4"),
            html.P("Interactive graph visualization with multiple representations", 
                   className="text-center text-muted")
        ])
    ]),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Graph Controls"),
                dbc.CardBody([
                    html.Label("Graph Type:"),
                    dcc.Dropdown(
                        id='graph-type',
                        options=[
                            {'label': 'Hierarchical Tree', 'value': 'hierarchical'},
                            {'label': 'Random Network', 'value': 'network'}
                        ],
                        value='hierarchical',
                        clearable=False
                    ),
                    html.Br(),
                    
                    html.Label("Visualization Type:"),
                    dcc.Dropdown(
                        id='viz-type',
                        options=[
                            {'label': 'Network Graph', 'value': 'network'},
                            {'label': 'Treemap', 'value': 'treemap'},
                            {'label': 'Sunburst', 'value': 'sunburst'}
                        ],
                        value='network',
                        clearable=False
                    ),
                    html.Br(),
                    
                    html.Label("Layout Algorithm:"),
                    dcc.Dropdown(
                        id='layout-type',
                        options=[
                            {'label': 'Spring (Force-directed)', 'value': 'spring'},
                            {'label': 'Circular', 'value': 'circular'},
                            {'label': 'Kamada-Kawai', 'value': 'kamada_kawai'},
                            {'label': 'Spectral', 'value': 'spectral'}
                        ],
                        value='spring',
                        clearable=False
                    ),
                    html.Br(),
                    
                    html.Label("Interaction Mode:"),
                    dcc.Dropdown(
                        id='interaction-mode',
                        options=[
                            {'label': 'Normal', 'value': 'normal'},
                            {'label': 'Focus + Context', 'value': 'focus_context'},
                            {'label': 'Fisheye', 'value': 'fisheye'}
                        ],
                        value='normal',
                        clearable=False
                    ),
                    html.Br(),
                    
                    dbc.Button("Regenerate Graph", id='regenerate-btn', 
                              color="primary", className="w-100"),
                ])
            ])
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Main Visualization"),
                dbc.CardBody([
                    dcc.Graph(
                        id='main-graph',
                        style={'height': '600px'},
                        config={
                            'displayModeBar': True,
                            'displaylogo': False,
                            'modeBarButtonsToAdd': ['pan2d', 'zoom2d', 'zoomIn2d', 'zoomOut2d', 'resetScale2d']
                        }
                    )
                ])
            ])
        ], width=6),
        
        dbc.Col([
            dbc.Card([
                dbc.CardHeader("Context View"),
                dbc.CardBody([
                    dcc.Graph(
                        id='context-graph',
                        style={'height': '280px'}
                    )
                ])
            ]),
            html.Br(),
            dbc.Card([
                dbc.CardHeader("Node Information"),
                dbc.CardBody([
                    html.Div(id='node-info', children=[
                        html.P("Click on a node to see details")
                    ])
                ])
            ])
        ], width=3)
    ], className="mt-3"),
    
    dcc.Store(id='graph-data'),
    dcc.Store(id='selected-node'),
    dcc.Store(id='animation-state')
    
], fluid=True)

# Callbacks
@app.callback(
    Output('graph-data', 'data'),
    [Input('regenerate-btn', 'n_clicks'),
     Input('graph-type', 'value')]
)
def update_graph_data(n_clicks, graph_type):
    if graph_type == 'hierarchical':
        G = graph_manager.create_sample_hierarchical_graph(depth=3, branching=3)
    else:
        G = graph_manager.create_sample_network_graph(n_nodes=20)
    
    return nx.node_link_data(G)

@app.callback(
    [Output('main-graph', 'figure'),
     Output('context-graph', 'figure')],
    [Input('graph-data', 'data'),
     Input('viz-type', 'value'),
     Input('layout-type', 'value'),
     Input('interaction-mode', 'value'),
     Input('main-graph', 'clickData'),
     Input('selected-node', 'data')]
)
def update_visualizations(graph_data, viz_type, layout_type, interaction_mode, 
                         click_data, selected_node):
    if not graph_data:
        return go.Figure(), go.Figure()
    
    G = nx.node_link_graph(graph_data)
    
    # Main visualization
    if viz_type == 'network':
        traces = converter.graph_to_network_layout(G, layout_type)
        main_fig = go.Figure(data=traces)
        main_fig.update_layout(
            showlegend=False,
            hovermode='closest',
            margin=dict(l=0, r=0, t=0, b=0),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white',
            transition={'duration': 500}
        )
    elif viz_type == 'treemap':
        main_fig = go.Figure(data=[converter.graph_to_treemap(G)])
        main_fig.update_layout(margin=dict(l=0, r=0, t=30, b=0))
    else:  # sunburst
        main_fig = go.Figure(data=[converter.graph_to_sunburst(G)])
        main_fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    
    # Context visualization (overview)
    context_traces = converter.graph_to_network_layout(G, 'spring')
    context_fig = go.Figure(data=context_traces)
    context_fig.update_layout(
        showlegend=False,
        hovermode=False,
        margin=dict(l=0, r=0, t=0, b=0),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='#f8f9fa'
    )
    
    return main_fig, context_fig

@app.callback(
    Output('node-info', 'children'),
    [Input('main-graph', 'clickData'),
     Input('graph-data', 'data')]
)
def display_node_info(click_data, graph_data):
    if not click_data or not graph_data:
        return [html.P("Click on a node to see details")]
    
    G = nx.node_link_graph(graph_data)
    
    # Lấy thông tin node từ click
    point = click_data['points'][0]
    if 'pointIndex' in point:
        node_idx = point['pointIndex']
        node_id = list(G.nodes())[node_idx]
        node_data = G.nodes[node_id]
        
        return [
            html.H5(f"Node: {node_data.get('label', node_id)}"),
            html.Hr(),
            html.P([html.Strong("Description: "), node_data.get('description', 'N/A')]),
            html.P([html.Strong("Category: "), node_data.get('category', 'N/A')]),
            html.P([html.Strong("Weight: "), str(node_data.get('weight', 0))]),
            html.P([html.Strong("Level: "), str(node_data.get('level', 0))]),
            html.P([html.Strong("Neighbors: "), str(len(list(G.neighbors(node_id))))]),
        ]
    
    return [html.P("Click on a node to see details")]

if __name__ == '__main__':
    app.run(debug=True, port=8050)