import plotly.graph_objects as go
import networkx as nx
import numpy as np
from typing import Optional, Dict, Any, Iterable, Set, List

class GraphConverter:
    """Chuyển đổi giữa các dạng biểu diễn đồ thị"""
    
    @staticmethod
    def _hierarchy_layout(G):
        """Bố trí cây theo level (đơn giản, không phụ thuộc thư viện ngoài)."""
        # Gom nodes theo level
        level_to_nodes = {}
        for n, data in G.nodes(data=True):
            lvl = data.get('level', 0)
            level_to_nodes.setdefault(lvl, []).append(n)
        
        pos = {}
        max_level = max(level_to_nodes.keys()) if level_to_nodes else 0
        for lvl, nodes in level_to_nodes.items():
            nodes_sorted = list(nodes)
            count = len(nodes_sorted)
            if count == 1:
                xs = [0.0]
            else:
                xs = list(np.linspace(-1.0, 1.0, count))
            y = -float(lvl) / max(1, max_level)
            for x, node in zip(xs, nodes_sorted):
                pos[node] = (float(x), float(y))
        
        # Điền cho nodes chưa có level
        for node in G.nodes():
            if node not in pos:
                pos[node] = (0.0, 0.0)
        return pos
    
    @staticmethod
    def _compute_layout(G, layout_type: str, dim: int = 2):
        if layout_type == 'tree':
            pos2d = GraphConverter._hierarchy_layout(G)
            if dim == 3:
                return {n: (x, y, 0.0) for n, (x, y) in pos2d.items()}
            return pos2d
        if dim == 3:
            return nx.spring_layout(G, dim=3, seed=42)
        layout_functions = {
            'spring': nx.spring_layout,
            'circular': nx.circular_layout,
            'kamada_kawai': nx.kamada_kawai_layout,
            'spectral': nx.spectral_layout
        }
        layout_fn = layout_functions.get(layout_type, nx.spring_layout)
        return layout_fn(G, seed=42) if layout_fn is nx.spring_layout else layout_fn(G)
    
    @staticmethod
    def graph_to_network_layout(
        G: nx.Graph,
        layout_type: str = 'spring',
        pos: Optional[Dict[Any, Any]] = None,
        selected_nodes: Optional[Iterable[Any]] = None,
        hidden_nodes: Optional[Iterable[Any]] = None,
        focus_context: Optional[Dict[str, Set[Any]]] = None,
        fisheye: Optional[Dict[str, Any]] = None,
        dim: int = 2
    ) -> List[go.BaseTraceType]:
        """Sinh traces cho network graph 2D/3D, hỗ trợ highlight, ẩn, fisheye, focus-context.

        - pos: có thể truyền vào để giữ vị trí ổn định giữa các lần render
        - selected_nodes: danh sách node cần highlight
        - hidden_nodes: các node bị ẩn (không vẽ)
        - focus_context: {'focus': set, 'context': set, 'hidden': set}
        - fisheye: {'focus_node': id, 'strength': float, 'radius': float}
        - dim: 2 hoặc 3
        """
        from .graph_processor import InteractionProcessor  # tránh import vòng
        
        if hidden_nodes:
            visible = [n for n in G.nodes() if n not in set(hidden_nodes)]
            G_vis = G.subgraph(visible).copy()
        else:
            G_vis = G
        
        selected_set = set(selected_nodes or [])
        
        # Tính layout nếu chưa có
        if pos is None:
            pos = GraphConverter._compute_layout(G_vis, layout_type, dim=dim)
        else:
            # chỉ giữ pos cho nodes đang visible
            pos = {n: tuple(pos[n]) for n in pos if n in G_vis}
            # nếu thiếu, tính thêm
            missing = [n for n in G_vis if n not in pos]
            if missing:
                computed = GraphConverter._compute_layout(G_vis, layout_type, dim=dim)
                for n in missing:
                    pos[n] = computed[n]
        
        # Fisheye
        if fisheye and 'focus_node' in fisheye and fisheye['focus_node'] in G_vis:
            strength = float(fisheye.get('strength', 2.0))
            radius = float(fisheye.get('radius', 1.0))
            pos = InteractionProcessor.apply_fisheye(G_vis, pos, fisheye['focus_node'], strength, radius)
        
        # Focus-context: ẩn phần hidden nếu có
        if focus_context and 'hidden' in focus_context:
            hidden_fc = set(focus_context['hidden'])
            visible = [n for n in G_vis.nodes() if n not in hidden_fc]
            G_vis = G_vis.subgraph(visible).copy()
            pos = {n: p for n, p in pos.items() if n in G_vis}
        
        if dim == 3:
            # Edges
            edge_traces = []
            for u, v in G_vis.edges():
                if u not in pos or v not in pos:
                    continue
                x0, y0, z0 = pos[u]
                x1, y1, z1 = pos[v]
                edge_traces.append(
                    go.Scatter3d(
                        x=[x0, x1, None], y=[y0, y1, None], z=[z0, z1, None],
                        mode='lines',
                        line=dict(width=2, color='#999'),
                        hoverinfo='none',
                        showlegend=False
                    )
                )
            # Nodes
            xs, ys, zs, texts, colors, sizes, ids = [], [], [], [], [], [], []
            for n in G_vis.nodes():
                if n not in pos:
                    continue
                x, y, z = pos[n]
                data = G_vis.nodes[n]
                xs.append(x); ys.append(y); zs.append(z); ids.append(n)
                texts.append(f"{data.get('label', n)}<br>Level: {data.get('level', 0)}<br>Weight: {data.get('weight', 0)}")
                base_color = data.get('color', '#3498db')
                if n in selected_set:
                    colors.append('#FFD700')
                else:
                    colors.append(base_color)
                base_size = data.get('size', 15)
                sizes.append(base_size * (1.5 if n in selected_set else 1.0))
            node_trace = go.Scatter3d(
                x=xs, y=ys, z=zs,
                mode='markers',
                hovertext=texts,
                hoverinfo='text',
                marker=dict(size=sizes, color=colors, line=dict(width=0.5, color='white')),
                customdata=ids
            )
            return edge_traces + [node_trace]
        
        # 2D
        edge_traces = []
        for u, v in G_vis.edges():
            if u not in pos or v not in pos:
                continue
            x0, y0 = pos[u]
            x1, y1 = pos[v]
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
        
        node_x, node_y, node_text, node_colors, node_sizes, node_ids = [], [], [], [], [], []
        for n in G_vis.nodes():
            if n not in pos:
                continue
            x, y = pos[n]
            data = G_vis.nodes[n]
            node_x.append(x)
            node_y.append(y)
            node_ids.append(n)
            node_text.append(f"{data.get('label', n)}<br>Category: {data.get('category', 'N/A')}<br>Weight: {data.get('weight', 0)}<br>Level: {data.get('level', 0)}")
            base_color = data.get('color', '#3498db')
            if selected_set and n in selected_set:
                node_colors.append('#FFD700')
            elif focus_context and 'focus' in focus_context and n in focus_context['focus']:
                node_colors.append('#FFD700')
            elif focus_context and 'context' in focus_context and n in focus_context['context']:
                node_colors.append('#95a5a6')
            else:
                node_colors.append(base_color)
            base_size = data.get('size', 15)
            node_sizes.append(base_size * (1.5 if n in selected_set else 1.0))
        
        node_trace = go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            text=[str(n) for n in node_ids],
            textposition="top center",
            textfont=dict(size=10),
            hovertext=node_text,
            hoverinfo='text',
            marker=dict(
                size=node_sizes,
                color=node_colors,
                line=dict(width=2, color='white')
            ),
            customdata=node_ids
        )
        return edge_traces + [node_trace]
    
    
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
