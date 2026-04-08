
import os
from algs4.edge_weighted_digraph import EdgeWeightedDigraph
from algs4.directed_edge import DirectedEdge
from algs4.directed_eulerian_cycle import DirectedEulerianCycle

arquivo = os.path.join(os.path.dirname(__file__), "..",
                       "dados", "entrada_eulerizada.txt")

# vertices enum
# a - 0
# b - 1
# c - 2
# ....
vertices = [ chr(i+97)  for i in range(26)]

f = open(arquivo)
V = int(f.readline())
E = int(f.readline())

digraph = EdgeWeightedDigraph(V)
for i in range(E):
    v, w, weight = f.readline().split()
    digraph.add_edge(DirectedEdge(int(v), int(w), float(weight)))

print("grau de saida e de entrada de cada vertice")
balanceado = True
for i in range(V):
    print(f"vertice {vertices[i]}\n  entrada: {digraph.indegree(i)}\n  saida: {digraph.outdegree(i)}")
    if digraph.indegree(i) != digraph.outdegree(i):
        balanceado = False

if (balanceado):
    print("\no grafo está balanceado")
else:
    print("\no grafo não está balanceado")
    exit()

ciclo_euleriano = DirectedEulerianCycle(digraph).get_cycle()[::-1]

print("\nCICLO EUCLIDIANO")
print([vertices[i] for i in ciclo_euleriano])

custo_total = 0.0    
for i in range(len(ciclo_euleriano) - 1):
    u = ciclo_euleriano[i]
    v = ciclo_euleriano[i + 1]
    
    for edge in digraph.adj[u]:
        if edge.To() == v:
            custo_total += edge.weight
            break


print(f"\ncusto total do percurso: {custo_total}")
