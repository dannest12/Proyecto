import csv
import networkx as nx

# Cargar grafo como no dirigido
G = nx.Graph()
with open("conexiones.csv", newline='', encoding='utf-8-sig') as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        u = fila["origen"].strip()
        v = fila["destino"].strip()
        distancia = float(fila["distancia"])
        tiempo = float(fila["tiempo"])
        capacidad = float(fila["capacidad"])
        G.add_edge(u, v, distancia=distancia, tiempo=tiempo, capacidad=capacidad)

# Detectar nodos sin camino desde CG
componentes = list(nx.connected_components(G))
for comp in componentes:
    if "CG" in comp:
        conectados = comp
        break

no_conectados = set(G.nodes) - conectados

# Sugerir conexiones mínimas sin duplicados
print("\n🔧 Conexiones mínimas necesarias (sin duplicados):")
for nodo in sorted(no_conectados):
    for conectado in sorted(conectados):
        if not G.has_edge(nodo, conectado):
            print(f"{nodo},{conectado},30,40,24000")
            break
