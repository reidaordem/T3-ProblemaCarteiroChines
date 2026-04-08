

from algs4.edge_weighted_digraph import EdgeWeightedDigraph

class DirectedEulerianCycle:

    def __init__(self, digraph: EdgeWeightedDigraph):
        self.cycle = None

        if digraph.E == 0:
            return

        for v in range(digraph.V):
            if digraph.outdegree(v) != digraph.indegree(v):
                return 

        # cria iteradores das listas de adjacência
        adj = [iter(digraph.adj[v]) for v in range(digraph.V)]

        s = self._non_isolated_vertex(digraph)
        stack = [s]

        self.cycle = []

        # DFS estilo Hierholzer
        while len(stack) != 0:
            v = stack.pop()
            while True:
                try:
                    edge = next(adj[v])
                    stack.append(v)
                    v = edge.To()         
                except StopIteration:
                    break
            
            self.cycle.append(v)

        # verifica se usou todas as arestas
        if len(self.cycle) != digraph.E + 1:
            self.cycle = None

    def get_cycle(self):
        return self.cycle
        
    def has_eulerian_cycle(self):
        return self.cycle is not None

    def _non_isolated_vertex(self, digraph):
        for v in range(digraph.V):
            if digraph.outdegree(v) > 0:
                return v
        return -1
