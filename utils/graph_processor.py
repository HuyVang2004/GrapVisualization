import numpy as np
import networkx as nx
import plotly.graph_objects as go

class InteractionProcessor:
    """Xử lý các tương tác nâng cao"""
    
    @staticmethod
    def apply_fisheye(G, pos, focus_node, distortion=2.0):
        """Áp dụng hiệu ứng fisheye"""
        if focus_node not in pos:
            return pos
        
        focus_x, focus_y = pos[focus_node]
        new_pos = {}
        
        for node in G.nodes():
            x, y = pos[node]
            dx, dy = x - focus_x, y - focus_y
            distance = np.sqrt(dx**2 + dy**2)
            
            if distance > 0:
                factor = distortion * distance / (1 + distortion * distance)
                new_pos[node] = (focus_x + dx * factor, focus_y + dy * factor)
            else:
                new_pos[node] = (x, y)
        
        return new_pos
    
    @staticmethod
    def get_focus_context_data(G, focus_nodes, context_depth=2):
        """Lấy dữ liệu focus và context"""
        focus_set = set(focus_nodes)
        context_set = set()
        
        for node in focus_nodes:
            for _ in range(context_depth):
                neighbors = set(G.neighbors(node))
                context_set.update(neighbors)
        
        return {
            'focus': focus_set,
            'context': context_set - focus_set,
            'hidden': set(G.nodes()) - focus_set - context_set
        }
    
    @staticmethod
    def drill_down(G, node_id):
        """Drill down vào node cụ thể"""
        neighbors = list(G.neighbors(node_id))
        subgraph_nodes = [node_id] + neighbors
        return G.subgraph(subgraph_nodes)
    
    @staticmethod
    def roll_up(G, level):
        """Roll up theo level"""
        nodes_at_level = [n for n, data in G.nodes(data=True) 
                         if data.get('level', 0) <= level]
        return G.subgraph(nodes_at_level)