import networkx as nx

class FlujoVacunas:
    def __init__(self, grafo):
        self.grafo = grafo

    def flujo_total_desde_origen(self, origen, destinos):
        G_ext = self.grafo.copy()
        super_destino = "DESTINO_TOTAL"
        G_ext.add_node(super_destino)

        for d in destinos:
            G_ext.add_edge(d, super_destino, capacidad=float('inf'))

        flujo, red = nx.maximum_flow(G_ext, origen, super_destino, capacity='capacidad')
        return flujo, red, G_ext, super_destino
