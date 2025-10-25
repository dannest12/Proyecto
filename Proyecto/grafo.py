import csv
import networkx as nx

def cargar_grafo_desde_csv(ruta_archivo):
    G = nx.Graph()
    with open(ruta_archivo, newline='', encoding='utf-8-sig') as archivo:
        lector = csv.DictReader(archivo)
        for i, fila in enumerate(lector, start=2):
            try:
                origen = fila['origen'].strip()
                destino = fila['destino'].strip()
                distancia_raw = fila['distancia']
                tiempo_raw = fila['tiempo']

                if not distancia_raw or not tiempo_raw:
                    raise ValueError("Campo vacío")

                distancia = float(distancia_raw.strip())
                tiempo = float(tiempo_raw.strip())

                capacidad = distancia * 800
                if distancia > 40:
                    capacidad += 5000

                G.add_edge(origen, destino,
                           distancia=distancia,
                           tiempo=tiempo,
                           capacidad=capacidad)
            except Exception as e:
                print(f"⚠️ Fila {i} ignorada: {e} → {fila}")
    return G
