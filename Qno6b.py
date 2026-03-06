"""
Task 6 - Part A: Problem Modeling
Emergency Supply Logistics After Earthquake
"""

import networkx as nx
import matplotlib.pyplot as plt
import math

class EmergencyLogisticsModel:
    """
    Part A: Problem Modeling (4 points)
    
    This class models the emergency supply logistics problem after an earthquake
    in Nepal, focusing on:
    1. Graph representation of road network
    2. Safety probability modeling
    3. Capacity/throughput modeling
    4. Mathematical formulation
    """
    
    def __init__(self):
        """Initialize the logistics model with the given data"""
        
        # Define all locations/nodes in the network
        self.locations = {
            'KTM': 'Kathmandu (Primary Supply Depot)',
            'JA': 'Junction A (Kalanki Chowk)',
            'JB': 'Junction B (Koteshwor Chowk)',
            'PH': 'Patan Hospital (Medical Facility)',
            'BS': 'Bhaktapur Shelter (Displaced Camp)'
        }
        
        # Safety probabilities data (Part 1 & 2)
        self.safety_data = [
            ('KTM', 'JA', 0.90),
            ('KTM', 'JB', 0.80),
            ('JA', 'KTM', 0.90),
            ('JA', 'PH', 0.95),
            ('JA', 'BS', 0.70),
            ('JB', 'KTM', 0.80),
            ('JB', 'JA', 0.60),
            ('JB', 'BS', 0.90),
            ('PH', 'JA', 0.95),
            ('PH', 'BS', 0.85),
            ('BS', 'JA', 0.70),
            ('BS', 'JB', 0.90),
            ('BS', 'PH', 0.85)
        ]
        
        # Capacity data (trucks/hour) for Part 3
        self.capacity_data = [
            ('KTM', 'JA', 10),
            ('KTM', 'JB', 15),
            ('JA', 'KTM', 10),
            ('JA', 'PH', 8),
            ('JA', 'BS', 5),
            ('JB', 'KTM', 15),
            ('JB', 'JA', 4),
            ('JB', 'BS', 12),
            ('PH', 'JA', 8),
            ('PH', 'BS', 6),
            ('BS', 'JA', 5),
            ('BS', 'JB', 12),
            ('BS', 'PH', 6)
        ]
        
        # Build the graph models
        self.build_safety_graph()
        self.build_capacity_graph()
    
    # ============================================
    # 1. GRAPH MODELING (1 point)
    # ============================================
    
    def build_safety_graph(self):
        """
        Build directed graph for safety analysis
        
        Mathematical Model:
        G_safety = (V, E) where:
        - V = {KTM, JA, JB, PH, BS}
        - E = {(u,v) | road exists from u to v}
        - w_safety(u,v) = p(u,v) where 0 ≤ p ≤ 1
        
        Returns: NetworkX DiGraph with safety probabilities
        """
        import networkx as nx
        
        # Create directed graph
        self.G_safety = nx.DiGraph()
        
        # Add nodes with descriptions
        for code, description in self.locations.items():
            self.G_safety.add_node(code, description=description)
        
        # Add edges with safety probabilities
        for src, dest, prob in self.safety_data:
            self.G_safety.add_edge(src, dest, 
                                  probability=prob,
                                  weight=-math.log(prob))  # For Dijkstra
        
        return self.G_safety
    
    def build_capacity_graph(self):
        """
        Build directed graph for capacity/flow analysis
        
        Mathematical Model:
        G_capacity = (V, E) where:
        - V = {KTM, JA, JB, PH, BS}
        - E = {(u,v) | road exists from u to v}
        - c(u,v) = capacity in trucks/hour
        
        Returns: NetworkX DiGraph with capacities
        """
        import networkx as nx
        
        # Create directed graph
        self.G_capacity = nx.DiGraph()
        
        # Add nodes
        for code, description in self.locations.items():
            self.G_capacity.add_node(code, description=description)
        
        # Add edges with capacities
        for src, dest, cap in self.capacity_data:
            self.G_capacity.add_edge(src, dest, capacity=cap)
        
        return self.G_capacity
    
    # ============================================
    # 2. MATHEMATICAL FORMULATION (1 point)
    # ============================================
    
    def formulate_safety_problem(self):
        """
        Mathematical formulation of the safety path problem
        
        Problem: Find path P* that maximizes safety
        Safety(P) = ∏ p(e) for all edges e in path P
        
        Equivalent to: Minimize ∑ [-ln(p(e))]
        
        Returns: Mathematical formulation as string
        """
        formulation = """
        MATHEMATICAL FORMULATION - SAFEST PATH PROBLEM
        ===============================================
        
        Given:
        ------
        - Directed graph G = (V, E)
        - Source s ∈ V (Kathmandu - KTM)
        - Target t ∈ V (Destination)
        - Each edge e = (u,v) has safety probability p(u,v) ∈ [0,1]
        
        Objective:
        ---------
        Find path P = (v₁, v₂, ..., vₖ) where v₁ = s, vₖ = t
        that maximizes:
        
        Safety(P) = ∏ p(vᵢ, vᵢ₊₁) for i = 1 to k-1
        
        Subject to:
        -----------
        - Path must be simple (no repeated vertices)
        - All edges must exist in the graph
        
        Transformation:
        ---------------
        Since maximizing product is computationally difficult,
        we transform using logarithms:
        
        max ∏ p(e) ≡ max ∑ ln(p(e)) ≡ min ∑ -ln(p(e))
        
        Let w(e) = -ln(p(e)), then:
        
        Safety(P) = exp(-∑ w(e))
        
        This becomes a shortest path problem with weights w(e).
        """
        return formulation
    
    def formulate_flow_problem(self):
        """
        Mathematical formulation of the maximum flow problem
        
        Problem: Find maximum number of trucks that can be sent
        from source to sink respecting edge capacities
        
        Returns: Mathematical formulation as string
        """
        formulation = """
        MATHEMATICAL FORMULATION - MAXIMUM FLOW PROBLEM
        ===============================================
        
        Given:
        ------
        - Directed graph G = (V, E)
        - Source s ∈ V (Kathmandu - KTM)
        - Sink t ∈ V (Destination)
        - Each edge e = (u,v) has capacity c(u,v) ≥ 0
        
        Variables:
        ---------
        - f(u,v) = flow on edge (u,v)
        
        Objective:
        ---------
        Maximize total flow from source to sink:
        
        maximize ∑ f(s,v) for all v ∈ V
        
        Subject to:
        -----------
        1. Capacity constraints: 0 ≤ f(u,v) ≤ c(u,v) for all (u,v) ∈ E
        
        2. Flow conservation (for all vertices except s and t):
           ∑ f(u,v) = ∑ f(v,w) for all v ∈ V \ {s,t}
           (incoming flow = outgoing flow)
        
        3. Non-negativity: f(u,v) ≥ 0 for all edges
        
        This is a linear programming problem solvable via
        Ford-Fulkerson or Edmonds-Karp algorithm.
        """
        return formulation
    
    # ============================================
    # 3. GRAPH PROPERTIES ANALYSIS (1 point)
    # ============================================
    
    def analyze_graph_properties(self):
        """
        Analyze properties of the road network graph
        
        Returns: Dictionary of graph properties
        """
        properties = {}
        
        # Basic properties
        properties['num_nodes'] = self.G_safety.number_of_nodes()
        properties['num_edges'] = self.G_safety.number_of_edges()
        
        # Degree analysis
        in_degrees = dict(self.G_safety.in_degree())
        out_degrees = dict(self.G_safety.out_degree())
        
        properties['avg_in_degree'] = sum(in_degrees.values()) / len(in_degrees)
        properties['avg_out_degree'] = sum(out_degrees.values()) / len(out_degrees)
        
        # Node with highest degree
        max_degree_node = max(dict(self.G_safety.degree()).items(), 
                             key=lambda x: x[1])
        properties['hub_node'] = {
            'node': max_degree_node[0],
            'degree': max_degree_node[1],
            'name': self.locations[max_degree_node[0]]
        }
        
        # Check connectivity
        properties['is_strongly_connected'] = nx.is_strongly_connected(self.G_safety)
        
        # Find cycles
        try:
            cycle = nx.find_cycle(self.G_safety)
            properties['has_cycle'] = True
            properties['example_cycle'] = cycle
        except:
            properties['has_cycle'] = False
        
        return properties
    
    # ============================================
    # 4. VISUALIZATION AND EXPLANATION (1 point)
    # ============================================
    
    def visualize_network(self, filename='network_graph.png'):
        """
        Create visualization of the road network
        """
        plt.figure(figsize=(15, 6))
        
        # Safety Network Plot
        plt.subplot(1, 2, 1)
        pos = nx.spring_layout(self.G_safety, seed=42)
        
        # Draw nodes
        nx.draw_networkx_nodes(self.G_safety, pos, node_color='lightblue', 
                              node_size=500)
        
        # Draw edges with varying colors based on safety
        edges = self.G_safety.edges()
        weights = [self.G_safety[u][v]['probability'] for u, v in edges]
        
        # Color edges: green (safe) to red (dangerous)
        nx.draw_networkx_edges(self.G_safety, pos, 
                              edge_color=weights,
                              edge_cmap=plt.cm.RdYlGn_r,
                              width=2, arrows=True)
        
        # Add labels
        nx.draw_networkx_labels(self.G_safety, pos, font_size=10, font_weight='bold')
        
        # Edge labels (safety probabilities)
        edge_labels = {(u, v): f"{self.G_safety[u][v]['probability']:.2f}" 
                      for u, v in self.G_safety.edges()}
        nx.draw_networkx_edge_labels(self.G_safety, pos, edge_labels, font_size=8)
        
        plt.title("Safety Network\n(Red = Dangerous, Green = Safe)", fontsize=12)
        plt.axis('off')
        
        # Capacity Network Plot
        plt.subplot(1, 2, 2)
        pos = nx.spring_layout(self.G_capacity, seed=42)
        
        # Draw nodes
        nx.draw_networkx_nodes(self.G_capacity, pos, node_color='lightgreen', 
                              node_size=500)
        
        # Draw edges
        nx.draw_networkx_edges(self.G_capacity, pos, width=2, arrows=True)
        
        # Add labels
        nx.draw_networkx_labels(self.G_capacity, pos, font_size=10, font_weight='bold')
        
        # Edge labels (capacities)
        edge_labels = {(u, v): f"{self.G_capacity[u][v]['capacity']}" 
                      for u, v in self.G_capacity.edges()}
        nx.draw_networkx_edge_labels(self.G_capacity, pos, edge_labels, font_size=8)
        
        plt.title("Capacity Network\n(Trucks/hour)", fontsize=12)
        plt.axis('off')
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"✓ Network visualization saved as '{filename}'")
    
    def print_model_summary(self):
        """
        Print comprehensive summary of the model
        """
        print("\n" + "="*80)
        print("EMERGENCY SUPPLY LOGISTICS - MODEL SUMMARY")
        print("="*80)
        
        # 1. Location Details
        print("\n📍 LOCATIONS:")
        print("-" * 40)
        for code, desc in self.locations.items():
            print(f"  {code}: {desc}")
        
        # 2. Safety Network
        print("\n🔰 SAFETY NETWORK (Probability):")
        print("-" * 40)
        print(f"{'From':<6} {'To':<6} {'Probability':<12}")
        print("-" * 40)
        for src, dest, prob in sorted(self.safety_data):
            print(f"{src:<6} {dest:<6} {prob:<12.2f}")
        
        # 3. Capacity Network
        print("\n📦 CAPACITY NETWORK (Trucks/hour):")
        print("-" * 40)
        print(f"{'From':<6} {'To':<6} {'Capacity':<12}")
        print("-" * 40)
        for src, dest, cap in sorted(self.capacity_data):
            print(f"{src:<6} {dest:<6} {cap:<12}")
        
        # 4. Graph Properties
        print("\n📊 GRAPH PROPERTIES:")
        print("-" * 40)
        props = self.analyze_graph_properties()
        print(f"  Number of nodes: {props['num_nodes']}")
        print(f"  Number of edges: {props['num_edges']}")
        print(f"  Average in-degree: {props['avg_in_degree']:.2f}")
        print(f"  Average out-degree: {props['avg_out_degree']:.2f}")
        print(f"  Hub node: {props['hub_node']['node']} - {props['hub_node']['name']}")
        print(f"  Strongly connected: {props['is_strongly_connected']}")
        print(f"  Contains cycles: {props['has_cycle']}")
        
        # 5. Mathematical Formulations
        print("\n🧮 MATHEMATICAL FORMULATIONS:")
        print("-" * 40)
        print(self.formulate_safety_problem())
        print(self.formulate_flow_problem())
        
        # 6. Problem Statement Recap
        print("\n🎯 PROBLEM STATEMENT:")
        print("-" * 40)
        print("""
        After a 7.8 magnitude earthquake in Nepal:
        - KTM: Primary supply depot at Tribhuvan International Airport
        - PH: Patan Hospital - needs medical supplies (prioritize safety)
        - BS: Bhaktapur Shelter - needs bulk supplies (prioritize volume)
        
        We need to:
        1. Find safest path to PH (maximize ∏ p(e))
        2. Find max flow to BS (maximize ∑ f(e))
        3. Compare and analyze trade-offs
        """)

# ============================================
# MAIN EXECUTION
# ============================================

def main():
    """Main function to demonstrate Part A modeling"""
    
    print("\n" + "="*80)
    print("TASK 6 - PART A: PROBLEM MODELING (4 points)")
    print("Emergency Supply Logistics After Earthquake")
    print("="*80)
    
    # Create the model
    model = EmergencyLogisticsModel()
    
    # Print comprehensive summary
    model.print_model_summary()
    
    # Create visualization
    try:
        model.visualize_network()
    except ImportError:
        print("\n⚠️  Note: Install 'networkx' and 'matplotlib' for visualization")
        print("pip install networkx matplotlib")
    
    print("\n" + "="*80)
    print("PART A COMPLETED ✓")
    print("="*80)

if __name__ == "__main__":
    main()