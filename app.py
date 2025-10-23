from utils.graph_processor import InteractionProcessor
from utils.data_manager import GraphDataManager
from utils.converter_graph import GraphConverter
import dash
from dash import dcc, html, Input, Output, State, callback_context, ALL
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import networkx as nx
import numpy as np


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
            html.H1("🎯 Advanced Graph Visualization System", className="text-center mb-3"),
            html.P("Interactive graph visualization with fisheye, drill-down, roll-up & 3D support", 
                   className="text-center text-muted mb-4")
        ])
    ]),
    
    # Main Control Panel
    dbc.Row([
        # Left sidebar - Graph Controls
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H5("📊 Graph Controls", className="mb-0")),
                dbc.CardBody([
                    # Graph Type
                    html.Label("Graph Type:", className="fw-bold"),
                    dcc.Dropdown(
                        id='graph-type',
                        options=[
                            {'label': '🌳 Hierarchical Tree', 'value': 'hierarchical'},
                            {'label': '🕸️ Random Network', 'value': 'network'}
                        ],
                        value='hierarchical',
                        clearable=False
                    ),
                    html.Br(),
                    
                    # Visualization Type
                    html.Label("Visualization Type:", className="fw-bold"),
                    dcc.Dropdown(
                        id='viz-type',
                        options=[
                            {'label': '🔵 2D Network Graph', 'value': 'network'},
                            {'label': '🔮 3D Network Graph', 'value': 'network3d'},
                            {'label': '📦 Treemap', 'value': 'treemap'},
                            {'label': '☀️ Sunburst', 'value': 'sunburst'}
                        ],
                        value='network',
                        clearable=False
                    ),
                    html.Br(),
                    
                    # Layout Algorithm (only for 2D/3D network)
                    html.Div(id='layout-container', children=[
                        html.Label("Layout Algorithm:", className="fw-bold"),
                        dcc.Dropdown(
                            id='layout-type',
                            options=[
                                {'label': '🌀 Spring (Force-directed)', 'value': 'spring'},
                                {'label': '⭕ Circular', 'value': 'circular'},
                                {'label': '🎯 Kamada-Kawai', 'value': 'kamada_kawai'},
                                {'label': '🌈 Spectral', 'value': 'spectral'}
                            ],
                            value='spring',
                            clearable=False
                        ),
                    ]),
                    html.Br(),
                    
                    # Regenerate button
                    dbc.Button("🎲 Regenerate Graph", id='regenerate-btn', 
                              color="primary", className="w-100 mb-2"),
                    dbc.Button("🔄 Reset All", id='reset-btn', 
                              color="secondary", className="w-100"),
                ])
            ], className="mb-3"),
            
            # Interaction Controls
            dbc.Card([
                dbc.CardHeader(html.H5("🎮 Interaction Controls", className="mb-0")),
                dbc.CardBody([
                    # Fisheye controls
                    html.Label("🔍 Fisheye Focus Node:", className="fw-bold"),
                    dcc.Input(
                        id='fisheye-node',
                        type='number',
                        placeholder='Enter node ID',
                        className='form-control mb-2',
                        min=0
                    ),
                    
                    html.Label("Fisheye Strength:", className="fw-bold"),
                    dcc.Slider(
                        id='fisheye-strength',
                        min=1,
                        max=5,
                        step=0.5,
                        value=2.0,
                        marks={i: str(i) for i in range(1, 6)},
                        tooltip={"placement": "bottom", "always_visible": True}
                    ),
                    html.Br(),
                    
                    # Hierarchy Level (Roll-up)
                    html.Label("📏 Hierarchy Level (Roll-up):", className="fw-bold"),
                    dcc.Slider(
                        id='hierarchy-level',
                        min=0,
                        max=3,
                        step=1,
                        value=3,
                        marks={i: f'L{i}' for i in range(4)},
                        tooltip={"placement": "bottom", "always_visible": True}
                    ),
                    html.Br(),
                    
                    # Context Depth (for drill-down)
                    html.Label("🎯 Context Depth:", className="fw-bold"),
                    dcc.Slider(
                        id='context-depth',
                        min=1,
                        max=3,
                        step=1,
                        value=2,
                        marks={i: str(i) for i in range(1, 4)},
                        tooltip={"placement": "bottom", "always_visible": True}
                    ),
                    html.Br(),
                    
                    # Action Buttons
                    html.Label("Actions:", className="fw-bold"),
                    dbc.ButtonGroup([
                        dbc.Button("👁️ Hide Selected", id='hide-selected-btn', 
                                  color="warning", size="sm"),
                        dbc.Button("👁️‍🗨️ Show All", id='show-all-btn', 
                                  color="info", size="sm"),
                    ], className="w-100 mb-2"),
                    
                    dbc.Button("🔎 Drill-Down Selected", id='drill-down-btn', 
                              color="success", className="w-100"),
                ])
            ])
        ], width=3),
        
        # Main visualization area
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H5("Main Visualization", className="d-inline-block mb-0"),
                    dbc.Badge(id='graph-stats', color="info", className="ms-2")
                ]),
                dbc.CardBody([
                    dcc.Loading(
                        id="loading-main",
                        type="circle",
                        children=[
                            dcc.Graph(
                                id='main-graph',
                                style={'height': '600px'},
                                config={
                                    'displayModeBar': True,
                                    'displaylogo': False,
                                    'scrollZoom': True,
                                    'modeBarButtonsToAdd': ['pan2d', 'zoom2d', 'zoomIn2d', 'zoomOut2d', 'resetScale2d']
                                }
                            )
                        ]
                    )
                ])
            ])
        ], width=6),
        
        # Right sidebar - Context and Info
        dbc.Col([
            # Context View
            dbc.Card([
                dbc.CardHeader(html.H5("🗺️ Overview Map", className="mb-0")),
                dbc.CardBody([
                    dcc.Graph(
                        id='context-graph',
                        style={'height': '250px'},
                        config={'displayModeBar': False}
                    )
                ])
            ], className="mb-3"),
            
            # Node Information
            dbc.Card([
                dbc.CardHeader(html.H5("ℹ️ Node Details", className="mb-0")),
                dbc.CardBody([
                    html.Div(id='node-info', children=[
                        html.P("👆 Click on a node to see details", className="text-muted text-center")
                    ])
                ])
            ], className="mb-3"),
            
            # Selected Nodes
            dbc.Card([
                dbc.CardHeader(html.H5("✅ Selected Nodes", className="mb-0")),
                dbc.CardBody([
                    html.Div(id='selected-nodes-display', children=[
                        html.P("No nodes selected", className="text-muted text-center")
                    ])
                ])
            ])
        ], width=3)
    ], className="mt-3"),
    
    # Help Section
    dbc.Row([
        dbc.Col([
            dbc.Accordion([
                dbc.AccordionItem([
                    html.Ul([
                        html.Li("🖱️ Click on nodes to select/deselect them (multi-select with Ctrl/Cmd)"),
                        html.Li("🔍 Enter a node ID in 'Fisheye Focus' to apply fisheye distortion"),
                        html.Li("📏 Adjust 'Hierarchy Level' slider to roll-up and hide deeper levels"),
                        html.Li("🔎 Select nodes and click 'Drill-Down' to focus on selected area"),
                        html.Li("👁️ Use 'Hide Selected' to temporarily hide selected nodes"),
                        html.Li("🖱️ Drag to pan, scroll to zoom, use toolbar for more options"),
                        html.Li("🔮 Try 3D visualization and use mouse to rotate the graph"),
                    ], className="mb-0")
                ], title="📖 User Guide")
            ])
        ])
    ], className="mt-3"),
    
    # Hidden stores for state management
    dcc.Store(id='graph-data'),
    dcc.Store(id='selected-nodes', data=[]),
    dcc.Store(id='hidden-nodes', data=[]),
    dcc.Store(id='current-layout-pos', data={}),
    dcc.Store(id='drill-down-active', data=False)
    
], fluid=True)

# =====================================================================
# CALLBACKS
# =====================================================================

# Update graph data when regenerating or changing graph type
@app.callback(
    [Output('graph-data', 'data'),
     Output('drill-down-active', 'data')],
    [Input('regenerate-btn', 'n_clicks'),
     Input('graph-type', 'value'),
     Input('reset-btn', 'n_clicks')]
)
def update_graph_data(n_clicks, graph_type, reset_clicks):
    ctx = callback_context
    if not ctx.triggered:
        G = graph_manager.graph
    else:
        trigger = ctx.triggered[0]['prop_id'].split('.')[0]
        if graph_type == 'hierarchical':
            G = graph_manager.create_sample_hierarchical_graph(depth=3, branching=3)
        else:
            G = graph_manager.create_sample_network_graph(n_nodes=25)
    
    return nx.node_link_data(G), False


# Handle node selection
@app.callback(
    Output('selected-nodes', 'data'),
    [Input('main-graph', 'clickData'),
     Input('reset-btn', 'n_clicks')],
    [State('selected-nodes', 'data'),
     State('graph-data', 'data')]
)
def handle_node_selection(click_data, reset_clicks, selected_nodes, graph_data):
    ctx = callback_context
    if not ctx.triggered:
        return selected_nodes or []
    
    trigger = ctx.triggered[0]['prop_id'].split('.')[0]
    
    if trigger == 'reset-btn':
        return []
    
    if not click_data or not graph_data:
        return selected_nodes or []
    
    # Get clicked node
    point = click_data['points'][0]
    if 'customdata' not in point:
        return selected_nodes or []
    
    clicked_node = point['customdata']
    selected_nodes = selected_nodes or []
    
    # Toggle selection
    if clicked_node in selected_nodes:
        selected_nodes.remove(clicked_node)
    else:
        selected_nodes.append(clicked_node)
    
    return selected_nodes


# Handle hide/show nodes
@app.callback(
    Output('hidden-nodes', 'data'),
    [Input('hide-selected-btn', 'n_clicks'),
     Input('show-all-btn', 'n_clicks'),
     Input('reset-btn', 'n_clicks')],
    [State('selected-nodes', 'data'),
     State('hidden-nodes', 'data')]
)
def handle_hide_show(hide_clicks, show_clicks, reset_clicks, selected_nodes, hidden_nodes):
    ctx = callback_context
    if not ctx.triggered:
        return hidden_nodes or []
    
    trigger = ctx.triggered[0]['prop_id'].split('.')[0]
    
    if trigger == 'show-all-btn' or trigger == 'reset-btn':
        return []
    
    if trigger == 'hide-selected-btn' and selected_nodes:
        hidden_nodes = hidden_nodes or []
        # Add selected nodes to hidden nodes
        for node in selected_nodes:
            if node not in hidden_nodes:
                hidden_nodes.append(node)
        return hidden_nodes
    
    return hidden_nodes or []


# Handle drill-down
@app.callback(
    [Output('graph-data', 'data', allow_duplicate=True),
     Output('drill-down-active', 'data', allow_duplicate=True)],
    [Input('drill-down-btn', 'n_clicks')],
    [State('selected-nodes', 'data'),
     State('graph-data', 'data'),
     State('context-depth', 'value')],
    prevent_initial_call=True
)
def handle_drill_down(n_clicks, selected_nodes, graph_data, context_depth):
    if not n_clicks or not selected_nodes or not graph_data:
        return graph_data, False
    
    G = nx.node_link_graph(graph_data)
    
    # Get all nodes within context depth from selected nodes
    nodes_to_include = set(selected_nodes)
    for node in selected_nodes:
        if node in G:
            # BFS to get neighbors within depth
            visited = {node}
            frontier = {node}
            for _ in range(context_depth):
                new_frontier = set()
                for n in frontier:
                    if n in G:
                        neighbors = set(G.neighbors(n))
                        new_frontier.update(neighbors - visited)
                visited.update(new_frontier)
                frontier = new_frontier
            nodes_to_include.update(visited)
    
    # Create subgraph
    if nodes_to_include:
        G_drill = G.subgraph(list(nodes_to_include)).copy()
        return nx.node_link_data(G_drill), True
    
    return graph_data, False


# Main visualization update
@app.callback(
    [Output('main-graph', 'figure'),
     Output('context-graph', 'figure'),
     Output('current-layout-pos', 'data'),
     Output('graph-stats', 'children')],
    [Input('graph-data', 'data'),
     Input('viz-type', 'value'),
     Input('layout-type', 'value'),
     Input('fisheye-node', 'value'),
     Input('fisheye-strength', 'value'),
     Input('hierarchy-level', 'value'),
     Input('selected-nodes', 'data'),
     Input('hidden-nodes', 'data')],
    [State('current-layout-pos', 'data')]
)
def update_visualizations(graph_data, viz_type, layout_type, fisheye_node, 
                         fisheye_strength, hierarchy_level, selected_nodes,
                         hidden_nodes, current_pos):
    if not graph_data:
        return go.Figure(), go.Figure(), {}, ""
    
    G = nx.node_link_graph(graph_data)
    
    # Apply roll-up filter
    G_filtered = interaction_processor.roll_up(G, hierarchy_level)
    
    # Apply hidden nodes filter
    if hidden_nodes:
        visible_nodes = [n for n in G_filtered.nodes() if n not in hidden_nodes]
        G_filtered = G_filtered.subgraph(visible_nodes).copy()
    
    # Generate layout positions
    if viz_type in ['network', 'network3d']:
        layout_functions = {
            'spring': nx.spring_layout,
            'circular': nx.circular_layout,
            'kamada_kawai': nx.kamada_kawai_layout,
            'spectral': nx.spectral_layout
        }
        
        if viz_type == 'network3d':
            # 3D layout
            pos = layout_functions.get(layout_type, nx.spring_layout)(G_filtered, dim=3)
        else:
            # 2D layout
            pos = layout_functions.get(layout_type, nx.spring_layout)(G_filtered)
            
            # Apply fisheye if specified
            if fisheye_node is not None and fisheye_node in G_filtered.nodes():
                pos = interaction_processor.apply_fisheye(
                    G_filtered, pos, fisheye_node, fisheye_strength
                )
    else:
        pos = {}
    
    # Create main figure
    if viz_type == 'network':
        main_fig = create_2d_network_figure(G_filtered, pos, selected_nodes)
    elif viz_type == 'network3d':
        main_fig = create_3d_network_figure(G_filtered, pos, selected_nodes)
    elif viz_type == 'treemap':
        main_fig = go.Figure(data=[converter.graph_to_treemap(G_filtered)])
        main_fig.update_layout(margin=dict(l=0, r=0, t=30, b=0))
    else:  # sunburst
        main_fig = go.Figure(data=[converter.graph_to_sunburst(G_filtered)])
        main_fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    
    # Context visualization (overview) - always 2D network
    context_pos = nx.spring_layout(G, seed=42)
    context_fig = create_context_figure(G, context_pos, selected_nodes, list(G_filtered.nodes()))
    
    # Stats
    stats = f"{len(G_filtered.nodes())} nodes | {len(G_filtered.edges())} edges"
    
    # Save positions
    pos_data = {str(k): list(v) if isinstance(v, np.ndarray) else v for k, v in pos.items()}
    
    return main_fig, context_fig, pos_data, stats


def create_2d_network_figure(G, pos, selected_nodes):
    """Create 2D network visualization"""
    edge_traces = []
    for edge in G.edges():
        if edge[0] not in pos or edge[1] not in pos:
            continue
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_traces.append(
            go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=1.5, color='#888'),
                hoverinfo='none',
                showlegend=False
            )
        )
    
    # Nodes
    node_x, node_y, node_text, node_colors, node_sizes, node_ids = [], [], [], [], [], []
    for node in G.nodes():
        if node not in pos:
            continue
        x, y = pos[node]
        node_data = G.nodes[node]
        
        node_x.append(x)
        node_y.append(y)
        node_ids.append(node)
        
        # Hover text
        node_text.append(
            f"<b>{node_data.get('label', node)}</b><br>"
            f"Category: {node_data.get('category', 'N/A')}<br>"
            f"Weight: {node_data.get('weight', 0)}<br>"
            f"Level: {node_data.get('level', 0)}<br>"
            f"Neighbors: {len(list(G.neighbors(node)))}"
        )
        
        # Highlight selected nodes
        if selected_nodes and node in selected_nodes:
            node_colors.append('#FFD700')  # Gold
            node_sizes.append(node_data.get('size', 15) * 1.8)
        else:
            node_colors.append(node_data.get('color', '#3498db'))
            node_sizes.append(node_data.get('size', 15))
    
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=[str(n) for n in node_ids],
        textposition="top center",
        textfont=dict(size=9),
        hovertext=node_text,
        hoverinfo='text',
        marker=dict(
            size=node_sizes,
            color=node_colors,
            line=dict(width=2, color='white')
        ),
        customdata=node_ids
    )
    
    fig = go.Figure(data=edge_traces + [node_trace])
    fig.update_layout(
        showlegend=False,
        hovermode='closest',
        margin=dict(b=20, l=20, r=20, t=40),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='#f8f9fa',
        dragmode='pan',
        transition={'duration': 300}
    )
    
    return fig


def create_3d_network_figure(G, pos, selected_nodes):
    """Create 3D network visualization with rotation capability"""
    # Edges
    edge_traces = []
    for edge in G.edges():
        if edge[0] not in pos or edge[1] not in pos:
            continue
        x0, y0, z0 = pos[edge[0]]
        x1, y1, z1 = pos[edge[1]]
        edge_traces.append(
            go.Scatter3d(
                x=[x0, x1, None],
                y=[y0, y1, None],
                z=[z0, z1, None],
                mode='lines',
                line=dict(width=2, color='#888'),
                hoverinfo='none',
                showlegend=False
            )
        )
    
    # Nodes
    node_x, node_y, node_z, node_text, node_colors, node_sizes, node_ids = [], [], [], [], [], [], []
    for node in G.nodes():
        if node not in pos:
            continue
        x, y, z = pos[node]
        node_data = G.nodes[node]
        
        node_x.append(x)
        node_y.append(y)
        node_z.append(z)
        node_ids.append(node)
        
        node_text.append(
            f"<b>{node_data.get('label', node)}</b><br>"
            f"Category: {node_data.get('category', 'N/A')}<br>"
            f"Weight: {node_data.get('weight', 0)}"
        )
        
        if selected_nodes and node in selected_nodes:
            node_colors.append('#FFD700')
            node_sizes.append(node_data.get('size', 15) * 1.5)
        else:
            node_colors.append(node_data.get('color', '#3498db'))
            node_sizes.append(node_data.get('size', 15))
    
    node_trace = go.Scatter3d(
        x=node_x, y=node_y, z=node_z,
        mode='markers+text',
        text=[str(n) for n in node_ids],
        textposition="top center",
        textfont=dict(size=8),
        hovertext=node_text,
        hoverinfo='text',
        marker=dict(
            size=node_sizes,
            color=node_colors,
            line=dict(width=1, color='white')
        ),
        customdata=node_ids
    )
    
    fig = go.Figure(data=edge_traces + [node_trace])
    fig.update_layout(
        showlegend=False,
        hovermode='closest',
        margin=dict(l=0, r=0, t=0, b=0),
        scene=dict(
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, visible=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, visible=False),
            zaxis=dict(showgrid=False, zeroline=False, showticklabels=False, visible=False),
            bgcolor='#f8f9fa'
        ),
        scene_camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.5)
        )
    )
    
    return fig


def create_context_figure(G, pos, selected_nodes, visible_nodes):
    """Create overview/context figure"""
    # Edges (thin)
    edge_x, edge_y = [], []
    for edge in G.edges():
        if edge[0] not in pos or edge[1] not in pos:
            continue
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
    
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        mode='lines',
        line=dict(width=0.5, color='#ccc'),
        hoverinfo='none',
        showlegend=False
    )
    
    # Nodes (small)
    node_x, node_y, node_colors, node_sizes = [], [], [], []
    for node in G.nodes():
        if node not in pos:
            continue
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        
        # Color coding: selected (gold), visible (blue), hidden (gray)
        if selected_nodes and node in selected_nodes:
            node_colors.append('#FFD700')
            node_sizes.append(8)
        elif node in visible_nodes:
            node_colors.append('#3498db')
            node_sizes.append(5)
        else:
            node_colors.append('#bdc3c7')
            node_sizes.append(3)
    
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers',
        marker=dict(
            size=node_sizes,
            color=node_colors,
            line=dict(width=0.5, color='white')
        ),
        hoverinfo='none'
    )
    
    fig = go.Figure(data=[edge_trace, node_trace])
    fig.update_layout(
        showlegend=False,
        hovermode=False,
        margin=dict(l=0, r=0, t=0, b=0),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='#f8f9fa',
        paper_bgcolor='#f8f9fa'
    )
    
    return fig


# Display node information
@app.callback(
    Output('node-info', 'children'),
    [Input('main-graph', 'clickData'),
     Input('graph-data', 'data')]
)
def display_node_info(click_data, graph_data):
    if not click_data or not graph_data:
        return [html.P("👆 Click on a node to see details", className="text-muted text-center")]
    
    G = nx.node_link_graph(graph_data)
    
    # Get node from click
    point = click_data['points'][0]
    if 'customdata' not in point:
        return [html.P("👆 Click on a node to see details", className="text-muted text-center")]
    
    node_id = point['customdata']
    if node_id not in G.nodes():
        return [html.P("Node not found", className="text-muted text-center")]
    
    node_data = G.nodes[node_id]
    neighbors = list(G.neighbors(node_id))
    
    return [
        html.H6(f"🔷 {node_data.get('label', node_id)}", className="text-primary"),
        html.Hr(),
        html.P([html.Strong("Node ID: "), str(node_id)], className="mb-1"),
        html.P([html.Strong("Description: "), node_data.get('description', 'N/A')], className="mb-1"),
        html.P([html.Strong("Category: "), 
                dbc.Badge(node_data.get('category', 'N/A'), color="info")], className="mb-1"),
        html.P([html.Strong("Weight: "), str(node_data.get('weight', 0))], className="mb-1"),
        html.P([html.Strong("Level: "), str(node_data.get('level', 0))], className="mb-1"),
        html.P([html.Strong("Degree: "), str(len(neighbors))], className="mb-1"),
        html.Hr(),
        html.P(html.Strong("Neighbors:"), className="mb-1"),
        html.Div([
            dbc.Badge(f"{n}", color="secondary", className="me-1 mb-1") 
            for n in neighbors[:10]
        ] + ([html.P(f"... and {len(neighbors)-10} more", className="text-muted small")] if len(neighbors) > 10 else []))
    ]


# Display selected nodes
@app.callback(
    Output('selected-nodes-display', 'children'),
    [Input('selected-nodes', 'data')]
)
def display_selected_nodes(selected_nodes):
    if not selected_nodes:
        return [html.P("No nodes selected", className="text-muted text-center")]
    
    return [
        html.P(f"{len(selected_nodes)} node(s) selected:", className="fw-bold mb-2"),
        html.Div([
            dbc.Badge(f"{node}", color="warning", className="me-1 mb-1") 
            for node in selected_nodes
        ])
    ]


# Show/hide layout controls based on viz type
@app.callback(
    Output('layout-container', 'style'),
    [Input('viz-type', 'value')]
)
def toggle_layout_controls(viz_type):
    if viz_type in ['network', 'network3d']:
        return {'display': 'block'}
    return {'display': 'none'}


if __name__ == '__main__':
    app.run(debug=True, port=8050)
