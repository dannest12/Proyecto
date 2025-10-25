import networkx as nx

class MST:
    def __init__(self, grafo):
        self.grafo = grafo

    def mst_para_nodos(self, nodos):
        subgrafo = self.grafo.subgraph(nodos)
        mst = nx.minimum_spanning_tree(subgrafo, weight='distancia')
        return mst
