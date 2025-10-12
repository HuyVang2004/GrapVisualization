import plotly.graph_objects as go
import networkx as nx
import numpy as np
from typing import Dict, List, Tuple, Optional
import json

class GraphDataManager:
    """Quản lý dữ liệu đồ thị NetworkX"""
    
    def __init__(self):
        self.graph = nx.Graph()
        self.selected_nodes = set()
        self.hierarchy_levels = {}
        
    def create_sample_hierarchical_graph(self, depth=3, branching=3):
        """Tạo đồ thị phân cấp mẫu (cây thật sự, không có chu kỳ)"""
        self.graph = nx.balanced_tree(branching, depth)
        
        # Thêm metadata cho các nodes
        for node in self.graph.nodes():
            level = self._get_node_level(node, branching)
            self.graph.nodes[node].update({
                'label': f'Node {node}',
                'description': f'Description for node {node}',
                'category': f'Level {level}',
                'color': self._get_color_by_level(level, depth),
                'size': 20 - (level * 3),
                'weight': np.random.randint(1, 10),
                'level': level
            })
            self.hierarchy_levels[node] = level
        
        # Thêm metadata cho edges
        for edge in self.graph.edges():
            self.graph.edges[edge].update({
                'weight': np.random.randint(1, 5),
                'label': f'{edge[0]}-{edge[1]}'
            })
        
        return self.graph
    
    def create_sample_network_graph(self, n_nodes=20):
        """
        Tạo đồ thị mạng ngẫu nhiên, sau đó ép về dạng cây (để an toàn cho treemap/sunburst)
        """
        # 1. Tạo graph ngẫu nhiên (có thể chứa chu kỳ)
        G = nx.random_geometric_graph(n_nodes, 0.3)
        
        # 2. Ép về cây bằng cách lấy BFS-tree từ node gốc 0 (hoặc node gần nhất)
        if len(G) > 0:
            root = list(G.nodes())[0]
            T = nx.bfs_tree(G, source=root)
        else:
            T = nx.Graph()
        
        # 3. Lưu lại cây
        self.graph = T
        
        # 4. Thêm metadata
        for node in self.graph.nodes():
            self.graph.nodes[node].update({
                'label': f'N{node}',
                'description': f'Network node {node}',
                'category': 'Network (tree)',
                'color': '#3498db',
                'size': 15,
                'weight': np.random.randint(1, 10),
                'level': self._estimate_level(node)
            })
        
        for edge in self.graph.edges():
            self.graph.edges[edge].update({
                'weight': np.random.randint(1, 5),
                'label': f'{edge[0]}-{edge[1]}'
            })
        
        return self.graph

    def enforce_tree_structure(self):
        """
        Nếu graph hiện tại không phải là cây, tự động ép về BFS-tree.
        Dùng trước khi chuyển sang treemap hoặc sunburst.
        """
        if not nx.is_tree(self.graph):
            root = list(self.graph.nodes())[0]
            self.graph = nx.bfs_tree(self.graph, root)
        return self.graph
    
    def _get_node_level(self, node, branching):
        """Tính level của node trong cây (cho balanced_tree)"""
        if node == 0:
            return 0
        level = 0
        current = node
        while current > 0:
            current = (current - 1) // branching
            level += 1
        return level
    
    def _estimate_level(self, node):
        """Ước lượng level dựa trên khoảng cách từ node 0 (cho đồ thị không phân cấp)"""
        try:
            return nx.shortest_path_length(self.graph, source=0, target=node)
        except Exception:
            return 0
    
    def _get_color_by_level(self, level, max_depth):
        """Tạo màu dựa trên level"""
        colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
        return colors[level % len(colors)]
    
    def get_node_neighbors(self, node_id):
        """Lấy các node kề"""
        return list(self.graph.neighbors(node_id))
    
    def update_node_metadata(self, node_id, metadata: dict):
        """Cập nhật metadata của node"""
        self.graph.nodes[node_id].update(metadata)
    
    def get_subgraph(self, nodes):
        """
        Lấy subgraph từ danh sách nodes, đảm bảo subgraph là cây
        """
        sub = self.graph.subgraph(nodes).copy()
        if not nx.is_tree(sub):
            root = list(sub.nodes())[0]
            sub = nx.bfs_tree(sub, root)
        return sub
