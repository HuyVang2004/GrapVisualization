import numpy as np
import networkx as nx
import plotly.graph_objects as go

class InteractionProcessor:
    """Xử lý các tương tác nâng cao"""
    
    @staticmethod
    def apply_fisheye(G, pos, focus_node, strength: float = 2.0, radius: float = 1.0):
        """Áp dụng hiệu ứng fisheye (Furnas model) cho layout 2D.

        strength: độ méo; radius: bán kính chuẩn hóa (điều chỉnh tốc độ giảm méo theo khoảng cách).
        """
        if focus_node not in pos:
            return pos
        
        focus_x, focus_y = pos[focus_node]
        new_pos = {}
        
        for node in G.nodes():
            if node not in pos:
                continue
            x, y = pos[node]
            dx, dy = x - focus_x, y - focus_y
            distance = np.sqrt(dx**2 + dy**2)
            
            if distance == 0:
                new_pos[node] = (x, y)
                continue
            # Furnas fisheye transformation
            d = distance / max(radius, 1e-9)
            factor = (strength + 1) * d / (strength * d + 1)
            new_pos[node] = (focus_x + dx * factor, focus_y + dy * factor)
        
        return new_pos
    
    @staticmethod
    def get_focus_context_data(G, focus_nodes, depth: int = 2):
        """Phân loại nodes thành focus, context và hidden theo BFS depth."""
        if not focus_nodes:
            return {
                'focus': set(),
                'context': set(),
                'hidden': set(G.nodes())
            }
        
        focus_set = set(focus_nodes)
        visited = set(focus_set)
        frontier = set(focus_set)
        
        for _ in range(depth):
            next_frontier = set()
            for node in frontier:
                next_frontier.update(set(G.neighbors(node)) - visited)
            visited.update(next_frontier)
            frontier = next_frontier
        
        context_set = visited - focus_set
        hidden_set = set(G.nodes()) - visited
        
        return {
            'focus': focus_set,
            'context': context_set,
            'hidden': hidden_set
        }
    
    @staticmethod
    def drill_down(G, node_id, depth: int = 1):
        """Drill-down: lấy subgraph xung quanh node theo BFS depth."""
        if node_id not in G:
            return G.copy()
        
        included = {node_id}
        frontier = {node_id}
        for _ in range(depth):
            neighbors = set()
            for n in frontier:
                neighbors.update(G.neighbors(n))
            frontier = neighbors - included
            included.update(frontier)
        
        return G.subgraph(included).copy()
    
    @staticmethod
    def roll_up(G, level: int):
        """Roll-up: ẩn nodes có level lớn hơn ngưỡng."""
        nodes_at_level = [n for n, data in G.nodes(data=True)
                          if data.get('level', 0) <= level]
        return G.subgraph(nodes_at_level).copy()