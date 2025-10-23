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
                            {'label': 'Spectral', 'value': 'spectral'},
                            {'label': 'Tree (by level)', 'value': 'tree'}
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
                    
                    html.Label("View Dimension / Camera:"),
                    dcc.Dropdown(
                        id='view-dim',
                        options=[
                            {'label': '2D', 'value': '2d'},
                            {'label': '3D', 'value': '3d'}
                        ],
                        value='2d',
                        clearable=False
                    ),
                    html.Br(),
                    
                    html.Label("Fisheye Focus Node (ID):"),
                    dcc.Input(id='fisheye-node', type='number', placeholder='e.g., 0', debounce=True),
                    html.Br(), html.Br(),
                    html.Label("Fisheye Strength:"),
                    dcc.Slider(id='fisheye-strength', min=1, max=5, step=0.5, value=2.0,
                               marks={i: str(i) for i in range(1, 6)}),
                    html.Br(),
                    
                    html.Label("Roll-up Level (max level to show):"),
                    dcc.Slider(id='rollup-level', min=0, max=6, step=1, value=6,
                               marks={i: f'L{i}' for i in range(0, 7)}),
                    html.Br(),
                    
                    html.Label("Drill-down Depth (around selected):"),
                    dcc.Slider(id='drilldown-depth', min=0, max=3, step=1, value=1,
                               marks={i: str(i) for i in range(0, 4)}),
                    html.Br(),
                    
                    html.Label("Hide/Isolate Controls:"),
                    dbc.ButtonGroup([
                        dbc.Button("Hide Selected", id='btn-hide', color='secondary'),
                        dbc.Button("Isolate Selected", id='btn-isolate', color='warning'),
                        dbc.Button("Reset Hidden", id='btn-reset-hidden', color='light')
                    ], className='w-100'),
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
                            'scrollZoom': True,
                            'modeBarButtonsToAdd': ['pan2d', 'zoom2d', 'zoomIn2d', 'zoomOut2d', 'resetScale2d', 'orbitRotation', 'tableRotation']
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
    dcc.Store(id='selected-nodes', data=[]),
    dcc.Store(id='hidden-nodes', data=[]),
    dcc.Store(id='current-pos', data={}),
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
     Output('context-graph', 'figure'),
     Output('selected-nodes', 'data'),
     Output('hidden-nodes', 'data'),
     Output('current-pos', 'data')],
    [Input('graph-data', 'data'),
     Input('viz-type', 'value'),
     Input('layout-type', 'value'),
     Input('interaction-mode', 'value'),
     Input('view-dim', 'value'),
     Input('fisheye-node', 'value'),
     Input('fisheye-strength', 'value'),
     Input('rollup-level', 'value'),
     Input('drilldown-depth', 'value'),
     Input('main-graph', 'clickData'),
     Input('btn-hide', 'n_clicks'),
     Input('btn-isolate', 'n_clicks'),
     Input('btn-reset-hidden', 'n_clicks')],
    [State('selected-nodes', 'data'),
     State('hidden-nodes', 'data'),
     State('current-pos', 'data')]
)
def update_visualizations(graph_data, viz_type, layout_type, interaction_mode, view_dim,
                          fisheye_node, fisheye_strength, rollup_level, drilldown_depth,
                          click_data, btn_hide, btn_isolate, btn_reset_hidden,
                          selected_nodes, hidden_nodes, current_pos):
    if not graph_data:
        return go.Figure(), go.Figure(), [], [], {}
    
    ctx = callback_context
    trig = ctx.triggered[0]['prop_id'].split('.')[0] if ctx.triggered else None
    
    G = nx.node_link_graph(graph_data)
    
    # Selection toggle
    selected_nodes = list(selected_nodes or [])
    hidden_nodes = list(hidden_nodes or [])
    
    if trig == 'main-graph' and click_data and 'points' in click_data:
        pt = click_data['points'][0]
        node_id = pt.get('customdata')
        if node_id is not None:
            if node_id in selected_nodes:
                selected_nodes.remove(node_id)
            else:
                selected_nodes.append(node_id)
    
    # Hide / Isolate / Reset hidden
    if trig == 'btn-hide' and selected_nodes:
        new_hidden = set(hidden_nodes)
        new_hidden.update(selected_nodes)
        hidden_nodes = list(new_hidden)
    elif trig == 'btn-isolate' and selected_nodes:
        hidden_nodes = [n for n in G.nodes() if n not in set(selected_nodes)]
    elif trig == 'btn-reset-hidden':
        hidden_nodes = []
    
    # Roll-up
    from utils.graph_processor import InteractionProcessor as IP
    G_vis = IP.roll_up(G, int(rollup_level) if rollup_level is not None else 999)
    
    # Focus-context when interaction mode enabled
    focus_context = None
    if interaction_mode == 'focus_context' and selected_nodes:
        focus_context = IP.get_focus_context_data(G_vis, selected_nodes, depth=2)
    
    # Drill-down: nếu có selected và depth>0 => lấy subgraph xung quanh selected
    if drilldown_depth and selected_nodes:
        # hợp nhất vùng drill-down của tất cả selected
        include = set()
        for n in selected_nodes:
            sub = IP.drill_down(G_vis, n, depth=int(drilldown_depth))
            include.update(sub.nodes())
        G_vis = G_vis.subgraph(include).copy() if include else G_vis
    
    # Remove hidden nodes after roll-up/drill-down
    if hidden_nodes:
        G_vis = G_vis.subgraph([n for n in G_vis if n not in set(hidden_nodes)]).copy()
    
    # Prepare fisheye dict
    fisheye_cfg = None
    if interaction_mode == 'fisheye' and fisheye_node is not None:
        fisheye_cfg = {'focus_node': int(fisheye_node), 'strength': float(fisheye_strength or 2.0), 'radius': 1.5}

    # Build main figure based on viz type
    main_fig = go.Figure()
    new_pos = current_pos or {}
    if viz_type == 'network':
        pos = {int(k): tuple(v) for k, v in (current_pos or {}).items()} if current_pos else None
        dim = 3 if view_dim == '3d' else 2
        traces = converter.graph_to_network_layout(
            G_vis, layout_type, pos=pos, selected_nodes=selected_nodes,
            hidden_nodes=[], focus_context=focus_context, fisheye=fisheye_cfg, dim=dim
        )
        main_fig = go.Figure(data=traces)
        if dim == 3:
            main_fig.update_layout(
                scene=dict(
                    xaxis=dict(visible=False), yaxis=dict(visible=False), zaxis=dict(visible=False),
                    aspectmode='data'
                ),
                margin=dict(l=0, r=0, t=0, b=0)
            )
        else:
            main_fig.update_layout(
                showlegend=False,
                hovermode='closest',
                margin=dict(l=0, r=0, t=0, b=0),
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                plot_bgcolor='white',
                transition={'duration': 300}
            )
        # Persist pos back (only for 2D)
        try:
            if dim == 2 and traces:
                node_trace = traces[-1]
                xs = node_trace['x']
                ys = node_trace['y']
                ids = node_trace['customdata']
                new_pos = {int(i): (float(x), float(y)) for i, x, y in zip(ids, xs, ys)}
        except Exception:
            new_pos = current_pos or {}
    elif viz_type == 'treemap':
        main_fig = go.Figure(data=[converter.graph_to_treemap(G_vis)])
        main_fig.update_layout(margin=dict(l=0, r=0, t=30, b=0))
    elif viz_type == 'sunburst':
        main_fig = go.Figure(data=[converter.graph_to_sunburst(G_vis)])
        main_fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    
    # Context overview (always 2D spring)
    ctx_traces = converter.graph_to_network_layout(G, 'spring', dim=2)
    context_fig = go.Figure(data=ctx_traces)
    context_fig.update_layout(
        showlegend=False,
        hovermode=False,
        margin=dict(l=0, r=0, t=0, b=0),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='#f8f9fa'
    )
    
    return main_fig, context_fig, selected_nodes, hidden_nodes, new_pos

@app.callback(
    Output('node-info', 'children'),
    [Input('main-graph', 'clickData'),
     Input('graph-data', 'data')]
)
def display_node_info(click_data, graph_data):
    if not graph_data:
        return [html.P("Click on a node to see details")]
    G = nx.node_link_graph(graph_data)
    if not click_data or 'points' not in click_data:
        return [html.P("Click on a node to see details")]
    point = click_data['points'][0]
    node_id = point.get('customdata')
    if node_id is None or node_id not in G:
        return [html.P("Click on a node to see details")]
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

if __name__ == '__main__':
    app.run(debug=True, port=8050)