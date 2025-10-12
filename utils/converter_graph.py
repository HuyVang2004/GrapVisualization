import plotly.graph_objects as go
import networkx as nx
import numpy as np

class GraphConverter:
    """Chuyển đổi giữa các dạng biểu diễn đồ thị"""
    
    @staticmethod
    def graph_to_network_layout(G, layout_type='spring'):
        layout_functions = {
            'spring': nx.spring_layout,
            'circular': nx.circular_layout,
            'kamada_kawai': nx.kamada_kawai_layout,
            'spectral': nx.spectral_layout
        }
        pos = layout_functions.get(layout_type, nx.spring_layout)(G)
        
        edge_trace = []
        for edge in G.edges():
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            edge_trace.append(
                go.Scatter(
                    x=[x0, x1, None],
                    y=[y0, y1, None],
                    mode='lines',
                    line=dict(width=1, color='#888'),
                    hoverinfo='none',
                    showlegend=False
                )
            )
        
        node_x, node_y, node_text, node_colors, node_sizes = [], [], [], [], []
        for node in G.nodes():
            x, y = pos[node]
            node_data = G.nodes[node]
            node_x.append(x)
            node_y.append(y)
            node_text.append(f"{node_data.get('label', node)}<br>"
                             f"Category: {node_data.get('category', 'N/A')}<br>"
                             f"Weight: {node_data.get('weight', 0)}")
            node_colors.append(node_data.get('color', '#3498db'))
            node_sizes.append(node_data.get('size', 15))
        
        node_trace = go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            text=[G.nodes[node].get('label', str(node)) for node in G.nodes()],
            textposition="top center",
            hovertext=node_text,
            hoverinfo='text',
            marker=dict(
                size=node_sizes,
                color=node_colors,
                line=dict(width=2, color='white')
            )
        )
        return edge_trace + [node_trace]
    
    
    @staticmethod
    def graph_to_treemap(G, root=0):
        """Chuyển đồ thị phân cấp sang treemap (an toàn, không đệ quy vô hạn)"""
        if not nx.is_tree(G):
            G = nx.minimum_spanning_tree(G)

        if root not in G.nodes:
            root = list(G.nodes)[0]
        
        labels, parents, values, colors, texts = [], [], [], [], []
        visited = set()
        
        def traverse(node, parent_label=""):
            if node in visited:
                return
            visited.add(node)
            
            node_data = G.nodes[node]
            label = node_data.get('label', str(node))
            labels.append(label)
            parents.append(parent_label)
            values.append(node_data.get('weight', 1))
            colors.append(node_data.get('weight', 1))
            texts.append(f"{label}<br>"
                         f"{node_data.get('description', '')}<br>"
                         f"Weight: {node_data.get('weight', 0)}")
            
            for child in G.neighbors(node):
                if child not in visited:
                    traverse(child, label)
        
        traverse(root)
        
        return go.Treemap(
            labels=labels,
            parents=parents,
            values=values,
            text=texts,
            hoverinfo='text',
            marker=dict(
                colorscale='Viridis',
                colors=colors,
                cmid=np.mean(colors) if colors else 0,
                colorbar=dict(title="Weight")
            ),
            textposition='middle center'
        )

    @staticmethod
    def graph_to_sunburst(G, root=0):
        """Chuyển đồ thị phân cấp sang sunburst (an toàn, có visited set)"""
        if not nx.is_tree(G):
            G = nx.minimum_spanning_tree(G)
        
        if root not in G.nodes:
            root = list(G.nodes)[0]
        
        labels, parents, values, colors, texts = [], [], [], [], []
        visited = set()
        
        def traverse(node, parent_label="", level=0):
            if node in visited:
                return
            visited.add(node)
            
            node_data = G.nodes[node]
            label = node_data.get('label', str(node))
            labels.append(label)
            parents.append(parent_label)
            values.append(node_data.get('weight', 1))
            colors.append(level)
            texts.append(f"{label}<br>"
                         f"Level: {level}<br>"
                         f"Weight: {node_data.get('weight', 0)}")
            
            for child in G.neighbors(node):
                if child not in visited:
                    traverse(child, label, level + 1)
        
        traverse(root)
        
        return go.Sunburst(
            labels=labels,
            parents=parents,
            values=values,
            text=texts,
            hoverinfo='text',
            marker=dict(
                colorscale='Rainbow',
                colors=colors,
                cmid=np.mean(colors) if colors else 0
            ),
            branchvalues="total"
        )
