import networkx as nx
from agents import memory

G = memory.load_semantic_graph()
print(G.nodes())
print(G.edges(data=True))
