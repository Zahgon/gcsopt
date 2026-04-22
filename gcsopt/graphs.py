import numpy as np
import cvxpy as cp
from collections.abc import Iterable
from gcsopt.vertices import ConicVertex, ConvexVertex
from gcsopt.edges import ConicEdge, ConvexEdge
from gcsopt.graph_problems.shortest_path import shortest_path
from gcsopt.graph_problems.traveling_salesman import traveling_salesman
from gcsopt.graph_problems.facility_location import facility_location
from gcsopt.graph_problems.minimum_spanning_tree import minimum_spanning_tree
from gcsopt.graph_problems.from_ilp import from_ilp

class Graph:
    """
    Base class that contains the method that are common to GraphOfConicSets
    and GraphOfConvexSets.
    """

    def __init__(self, directed=True):
        self.vertices = []
        self.edges = []
        self.directed = directed
        self.value = None
        self.status = None
        self.solver_stats = None

    def has_vertex(self, name):
        return name in [vertex.name for vertex in self.vertices]
    
    def has_edge(self, name):
        if self.directed:
            return name in [edge.name for edge in self.edges]
        else:
            return set(name) in [set(edge.name) for edge in self.edges]

    def ensure_vertex_name_available(self, name):
        if self.has_vertex(name):
            raise ValueError(f"Vertex with name {name} is aleady defined.")
        
    def ensure_edge_name_available(self, tail_name, head_name):
        if not self.has_vertex(tail_name):
            raise ValueError(f"Vertex with name {tail_name} is not defined.")
        if not self.has_vertex(head_name):
            raise ValueError(f"Vertex with name {head_name} is not defined.")
        name = (tail_name, head_name)
        if self.has_edge(name):
            raise ValueError(f"Edge with name {name} is aleady defined.")
    
    def add_vertex(self, name, *args, **kwargs):
        pass

    def add_edge(self, tail, head, *args, **kwargs):
        pass

    def _add_vertex(self, name, *args, **kwargs):
        """
        This method must be overwritte by the derived class.
        """
        raise NotImplementedError

    def _add_edge(self, tail, head, *args, **kwargs):
        """
        This method must be overwritte by the derived class.
        """
        raise NotImplementedError
    
    def append_vertex(self, vertex):
        self.ensure_vertex_name_available(vertex.name)
        return self.vertices.append(vertex)

    def append_edge(self, edge):
        self.ensure_edge_name_available(edge.tail.name, edge.head.name)
        return self.edges.append(edge)

    def get_vertex(self, name):
        for vertex in self.vertices:
            if vertex.name == name:
                return vertex
        raise ValueError(f"There is no vertex with name {name}.")

    def get_edge(self, tail_name, head_name):
        pass

    def vertex_index(self, vertex):
        return self.vertices.index(vertex)

    def edge_index(self, edge):
        pass
    
    def _incoming_edge_indices(self, vertices):
        if not isinstance(vertices, Iterable):
            vertices = [vertices]
        def is_incoming(edge, vertices):
            return edge.tail not in vertices and edge.head in vertices
        return [k for k, edge in enumerate(self.edges) if is_incoming(edge, vertices)]
    
    def incoming_edge_indices(self, vertices):
        """
        Return indices of edges that are incoming to `vertices` (i.e., edges
        whose head is in `vertices` but tail is not).
        """
        if not self.directed:
            raise ValueError("Incoming edge indices cannot be computed for undirected graphs.")
        return self._incoming_edge_indices(vertices)
    
    def _outgoing_edge_indices(self, vertices):
        if not isinstance(vertices, Iterable):
            vertices = [vertices]
        def is_outgoing(edge, vertices):
            return edge.tail in vertices and edge.head not in vertices
        return [k for k, edge in enumerate(self.edges) if is_outgoing(edge, vertices)]

    def outgoing_edge_indices(self, vertices):
        """
        Return indices of edges that are outgoing from `vertices` (i.e., edges
        whose tail is in `vertices` but head is not).
        """
        if not self.directed:
            raise ValueError("Outgoing edge indices cannot be computed for undirected graphs.")
        return self._outgoing_edge_indices(vertices)

    def incident_edge_indices(self, vertices):
        """
        Return indices of edges that are incident with `vertices` (either
        incoming or outgoing).
        """
        incoming = self._incoming_edge_indices(vertices)
        outgoing = self._outgoing_edge_indices(vertices)
        return incoming + outgoing
    
    def induced_edge_indices(self, vertices):
        """
        Return indices of edges that have both ends in `vertices`.
        """
        def is_induced(edge, vertices):
            return (edge.tail in vertices) and (edge.head in vertices)
        return [k for k, edge in enumerate(self.edges) if is_induced(edge, vertices)]
    
    def _incoming_edges(self, vertices):
        pass

    def incoming_edges(self, vertices):
        """
        Return edges that are incoming to `vertices` (i.e., edges whose head is
        in `vertices` but tail is not).
        """
        pass

    def _outgoing_edges(self, vertices):
        pass
    
    def outgoing_edges(self, vertices):
        """
        Return edges that are outgoing from `vertices` (i.e., edges whose tail
        is in `vertices` but head is not).
        """
        pass
        
    def incident_edges(self, vertices):
        """
        Return edges that are incident with `vertices` (either incoming or
        outgoing).
        """
        pass
    
    def induced_edges(self, vertices):
        """
        Return edges that have both ends in `vertices`.
        """
        pass

    def num_vertices(self):
        """
        Return number of vertices in the graph.
        """
        return len(self.vertices)

    def num_edges(self):
        """
        Return number of edges in the graph.
        """
        return len(self.edges)
    
    def vertex_binaries(self):
        return np.array([vertex.binary_variable for vertex in self.vertices])

    def edge_binaries(self):
        return np.array([edge.binary_variable for edge in self.edges])
    
    def vertex_binary_values(self):
        pass

    def edge_binary_values(self):
        pass
    
    def add_disjoint_subgraph(self, graph):
        pass
    
    def graphviz(self):
        pass

class GraphOfConicSets(Graph):

    def __init__(self, directed=True):
        super().__init__(directed)

    def _add_vertex(self, name, size, id_to_range=None):
        pass

    def _add_edge(self, tail, head, size, id_to_range=None):
        pass
    
    def solve_shortest_path(self, source, target, binary=True, tol=1e-4, **kwargs):
        pass

    def solve_traveling_salesman(self, subtour_elimination=True, binary=True, tol=1e-4, **kwargs):
        pass
    
    def solve_facility_location(self, binary=True, tol=1e-4, **kwargs):
        pass
    
    def solve_minimum_spanning_tree(self, root=None, subtour_elimination=True, binary=True, tol=1e-4, **kwargs):
        """
        Parameter root is ignored for undirected graphs.
        """
        pass
    
    def solve_from_ilp(self, ilp_constraints, binary=True, tol=1e-4, **kwargs):
        pass

class GraphOfConvexSets(Graph):

    def __init__(self, directed=True):
        super().__init__(directed)
        
    def _add_vertex(self, name):
        pass

    def _add_edge(self, tail, head):
        pass

    def to_conic(self):

        # Initialize empty conic graph.
        conic_graph = GraphOfConicSets(directed=self.directed)

        # Add one vertex at the time.
        for convex_vertex in self.vertices:
            conic_vertex = convex_vertex.to_conic()
            conic_graph.append_vertex(conic_vertex)

        # Add one edge at the time.
        for convex_edge in self.edges:
            conic_tail = conic_graph.get_vertex(convex_edge.tail.name)
            conic_head = conic_graph.get_vertex(convex_edge.head.name)
            conic_edge = convex_edge.to_conic(conic_tail, conic_head)
            conic_graph.append_edge(conic_edge)

        return conic_graph

    def _set_solution(self, conic_graph):

        # Set problem value and stats.
        self.value = conic_graph.value
        self.status = conic_graph.status
        self.solver_stats = conic_graph.solver_stats

        # Set value of vertex variables for convex program.
        for convex_vertex, conic_vertex in zip(self.vertices, conic_graph.vertices):
            if conic_vertex.x.value is None:
                for variable in convex_vertex.variables:
                    variable.value = None
            else:
                for variable in convex_vertex.variables:
                    variable.value = conic_vertex.get_convex_variable_value(variable, conic_vertex.x.value)

        # Set value of edge variables for convex program.
        for convex_edge, conic_edge in zip(self.edges, conic_graph.edges):
            if conic_edge.x.value is None:
                for variable in convex_edge.variables:
                    variable.value = None
            else:
                for variable in convex_edge.variables:
                    variable.value = conic_edge.get_convex_variable_value(variable, conic_edge.x.value)
    
    def solve_shortest_path(self, source, target, binary=True, tol=1e-4, **kwargs):
        pass

    def solve_traveling_salesman(self, subtour_elimination=True, binary=True, tol=1e-4, **kwargs):
        pass
    
    def solve_facility_location(self, binary=True, tol=1e-4, **kwargs):
        pass
    
    def solve_minimum_spanning_tree(self, root=None, subtour_elimination=True, binary=True, tol=1e-4, **kwargs):
        """
        Parameter root is ignored for undirected graphs.
        """
        pass
    
    def solve_from_ilp(self, ilp_constraints, binary=True, tol=1e-4, **kwargs):
        pass

    # TODO: try to reuse the following method for all the graph problems.
    # TODO: add the following method also to the conic graph.
    def solve_shortest_path_with_rounding(self, source, target, rounding_fn, tol=1e-4, **kwargs):
        pass

    def solve_convex_restriction(self, vertices, edges, **kwargs):
        """
        Solves convex program obtained by discarding all the vertices and edges
        that are not in the given lists.
        """
        pass

    def plot_2d(self, **kwargs):
        pass

    def plot_2d_solution(self):
        pass
