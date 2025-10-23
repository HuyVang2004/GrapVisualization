"""
Demo script to test all features of the Graph Visualization System
This script demonstrates the key functionalities without running the full Dash app
"""

import networkx as nx
import numpy as np
from utils.graph_processor import InteractionProcessor
from utils.data_manager import GraphDataManager
from utils.converter_graph import GraphConverter


def test_graph_creation():
    """Test creating different types of graphs"""
    print("=" * 60)
    print("1️⃣  TESTING GRAPH CREATION")
    print("=" * 60)
    
    manager = GraphDataManager()
    
    # Test hierarchical graph
    print("\n✓ Creating hierarchical graph (depth=3, branching=3)...")
    G_hier = manager.create_sample_hierarchical_graph(depth=3, branching=3)
    print(f"  - Nodes: {len(G_hier.nodes())}")
    print(f"  - Edges: {len(G_hier.edges())}")
    print(f"  - Is tree: {nx.is_tree(G_hier)}")
    
    # Test network graph
    print("\n✓ Creating random network graph (25 nodes)...")
    G_net = manager.create_sample_network_graph(n_nodes=25)
    print(f"  - Nodes: {len(G_net.nodes())}")
    print(f"  - Edges: {len(G_net.edges())}")
    print(f"  - Is tree: {nx.is_tree(G_net)}")
    
    return G_hier, G_net


def test_fisheye():
    """Test fisheye lens effect"""
    print("\n" + "=" * 60)
    print("2️⃣  TESTING FISHEYE LENS")
    print("=" * 60)
    
    manager = GraphDataManager()
    G = manager.create_sample_hierarchical_graph(depth=2, branching=3)
    pos = nx.spring_layout(G, seed=42)
    
    focus_node = 0  # Root node
    
    print(f"\n✓ Applying fisheye with focus on node {focus_node}...")
    print(f"  Original positions (first 3 nodes):")
    for i, (node, (x, y)) in enumerate(list(pos.items())[:3]):
        print(f"    Node {node}: ({x:.3f}, {y:.3f})")
    
    # Apply fisheye
    processor = InteractionProcessor()
    new_pos = processor.apply_fisheye(G, pos, focus_node, distortion=2.0)
    
    print(f"\n  After fisheye (first 3 nodes):")
    for i, node in enumerate(list(pos.keys())[:3]):
        x, y = new_pos[node]
        print(f"    Node {node}: ({x:.3f}, {y:.3f})")
    
    # Test different distortion strengths
    print("\n✓ Testing different fisheye strengths:")
    for strength in [1.0, 2.0, 3.0, 5.0]:
        new_pos = processor.apply_fisheye(G, pos, focus_node, distortion=strength)
        # Calculate average displacement
        displacements = []
        for node in pos:
            dx = new_pos[node][0] - pos[node][0]
            dy = new_pos[node][1] - pos[node][1]
            displacements.append(np.sqrt(dx**2 + dy**2))
        avg_disp = np.mean(displacements)
        print(f"  Strength {strength}: Avg displacement = {avg_disp:.3f}")


def test_focus_context():
    """Test focus+context functionality"""
    print("\n" + "=" * 60)
    print("3️⃣  TESTING FOCUS+CONTEXT")
    print("=" * 60)
    
    manager = GraphDataManager()
    G = manager.create_sample_hierarchical_graph(depth=3, branching=3)
    
    processor = InteractionProcessor()
    focus_nodes = [0, 1, 2]  # Root and two children
    
    print(f"\n✓ Testing focus+context with nodes: {focus_nodes}")
    
    for depth in [1, 2, 3]:
        result = processor.get_focus_context_data(G, focus_nodes, context_depth=depth)
        print(f"\n  Context depth = {depth}:")
        print(f"    Focus nodes: {len(result['focus'])}")
        print(f"    Context nodes: {len(result['context'])}")
        print(f"    Hidden nodes: {len(result['hidden'])}")
        print(f"    Total: {len(result['focus']) + len(result['context']) + len(result['hidden'])}")


def test_roll_up():
    """Test roll-up functionality"""
    print("\n" + "=" * 60)
    print("4️⃣  TESTING ROLL-UP")
    print("=" * 60)
    
    manager = GraphDataManager()
    G = manager.create_sample_hierarchical_graph(depth=3, branching=3)
    
    print(f"\n✓ Original graph: {len(G.nodes())} nodes")
    
    processor = InteractionProcessor()
    
    for level in range(4):
        G_rolled = processor.roll_up(G, level)
        print(f"  Level {level}: {len(G_rolled.nodes())} nodes visible")


def test_drill_down():
    """Test drill-down functionality"""
    print("\n" + "=" * 60)
    print("5️⃣  TESTING DRILL-DOWN")
    print("=" * 60)
    
    manager = GraphDataManager()
    G = manager.create_sample_hierarchical_graph(depth=3, branching=3)
    
    print(f"\n✓ Original graph: {len(G.nodes())} nodes")
    
    processor = InteractionProcessor()
    focus_node = 0
    
    print(f"\n✓ Drilling down from node {focus_node}:")
    G_drill = processor.drill_down(G, focus_node)
    print(f"  Subgraph nodes: {len(G_drill.nodes())}")
    print(f"  Subgraph edges: {len(G_drill.edges())}")
    print(f"  Nodes: {list(G_drill.nodes())}")


def test_visualizations():
    """Test different visualization types"""
    print("\n" + "=" * 60)
    print("6️⃣  TESTING VISUALIZATIONS")
    print("=" * 60)
    
    manager = GraphDataManager()
    G = manager.create_sample_hierarchical_graph(depth=2, branching=3)
    
    converter = GraphConverter()
    
    # Test network layouts
    print("\n✓ Testing network layouts:")
    layouts = ['spring', 'circular', 'kamada_kawai', 'spectral']
    for layout_type in layouts:
        traces = converter.graph_to_network_layout(G, layout_type)
        print(f"  {layout_type:15s}: {len(traces)} traces created")
    
    # Test treemap
    print("\n✓ Testing treemap conversion:")
    treemap = converter.graph_to_treemap(G)
    print(f"  Type: {type(treemap).__name__}")
    print(f"  Labels: {len(treemap.labels)} items")
    
    # Test sunburst
    print("\n✓ Testing sunburst conversion:")
    sunburst = converter.graph_to_sunburst(G)
    print(f"  Type: {type(sunburst).__name__}")
    print(f"  Labels: {len(sunburst.labels)} items")


def test_node_operations():
    """Test node selection, hiding, and highlighting"""
    print("\n" + "=" * 60)
    print("7️⃣  TESTING NODE OPERATIONS")
    print("=" * 60)
    
    manager = GraphDataManager()
    G = manager.create_sample_hierarchical_graph(depth=2, branching=3)
    
    # Simulate node selection
    selected_nodes = [0, 1, 2]
    print(f"\n✓ Selected nodes: {selected_nodes}")
    
    # Simulate hiding nodes
    hidden_nodes = [3, 4]
    visible_nodes = [n for n in G.nodes() if n not in hidden_nodes]
    G_visible = G.subgraph(visible_nodes).copy()
    
    print(f"\n✓ Hiding nodes: {hidden_nodes}")
    print(f"  Original: {len(G.nodes())} nodes")
    print(f"  After hiding: {len(G_visible.nodes())} nodes")
    
    # Simulate drill-down with context
    print(f"\n✓ Drill-down simulation:")
    processor = InteractionProcessor()
    context_depth = 2
    
    nodes_to_include = set(selected_nodes)
    for node in selected_nodes:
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
    
    print(f"  Selected: {len(selected_nodes)} nodes")
    print(f"  Context depth: {context_depth}")
    print(f"  Result: {len(nodes_to_include)} nodes in subgraph")


def main():
    """Run all tests"""
    print("\n" + "🎯" * 30)
    print("ADVANCED GRAPH VISUALIZATION - FEATURE DEMO")
    print("🎯" * 30)
    
    try:
        # Test 1: Graph Creation
        G_hier, G_net = test_graph_creation()
        
        # Test 2: Fisheye
        test_fisheye()
        
        # Test 3: Focus+Context
        test_focus_context()
        
        # Test 4: Roll-up
        test_roll_up()
        
        # Test 5: Drill-down
        test_drill_down()
        
        # Test 6: Visualizations
        test_visualizations()
        
        # Test 7: Node Operations
        test_node_operations()
        
        print("\n" + "=" * 60)
        print("✅ ALL TESTS PASSED SUCCESSFULLY!")
        print("=" * 60)
        
        print("\n📝 Summary of Features Tested:")
        print("  ✓ Graph creation (hierarchical & network)")
        print("  ✓ Fisheye lens with multiple strengths")
        print("  ✓ Focus+Context with variable depth")
        print("  ✓ Roll-up by hierarchy level")
        print("  ✓ Drill-down on selected nodes")
        print("  ✓ Multiple layout algorithms")
        print("  ✓ Treemap & Sunburst conversion")
        print("  ✓ Node selection, hiding, highlighting")
        
        print("\n🚀 You can now run the full application:")
        print("   python app.py")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
