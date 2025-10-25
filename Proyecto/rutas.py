import networkx as nx

class Rutas:
    def __init__(self, grafo):
        self.grafo = grafo

    def camino_mas_corto(self, origen, destino):
        try:
            ruta = nx.shortest_path(self.grafo, source=origen, target=destino, weight='distancia')
            distancia = sum(self.grafo[u][v]['distancia'] for u, v in zip(ruta, ruta[1:]))
            tiempo = sum(self.grafo[u][v]['tiempo'] for u, v in zip(ruta, ruta[1:]))
            return ruta, distancia, tiempo
        except nx.NetworkXNoPath:
            return [origen, destino], float('inf'), float('inf')