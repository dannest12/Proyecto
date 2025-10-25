from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QTextEdit
)

from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as Canvas
import networkx as nx
from networkx.drawing.nx_pydot import graphviz_layout
from grafo import cargar_grafo_desde_csv
from rutas import Rutas
from mst import MST
from flujo import FlujoVacunas
from networkx.drawing.nx_pydot import graphviz_layout

G = cargar_grafo_desde_csv("conexiones.csv")

class VentanaMenu(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Menú principal")
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Selecciona una opción:"))

        btn_dijkstra = QPushButton("Camino más corto")
        btn_dijkstra.clicked.connect(self.abrir_dijkstra)
        layout.addWidget(btn_dijkstra)

        btn_mst = QPushButton("Árbol recubridor mínimo")
        btn_mst.clicked.connect(self.abrir_mst)
        layout.addWidget(btn_mst)

        btn_flujo = QPushButton("Flujo máximo")
        btn_flujo.clicked.connect(self.abrir_flujo)
        layout.addWidget(btn_flujo)

        self.setLayout(layout)

    def abrir_dijkstra(self):
        self.hide()
        self.ventana_dijkstra = VentanaDijkstra(self)
        self.ventana_dijkstra.show()

    def abrir_mst(self):
        self.hide()
        self.ventana_mst = VentanaMST(self)
        self.ventana_mst.show()

    def abrir_flujo(self):
        self.hide()
        self.ventana_flujo = VentanaFlujo(self)
        self.ventana_flujo.show()

class VentanaDijkstra(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.setWindowTitle("Camino más corto")
        self.menu = menu
        layout = QVBoxLayout()

        self.origen = QLineEdit()
        self.origen.setPlaceholderText("Código de origen")
        layout.addWidget(self.origen)

        self.destino = QLineEdit()
        self.destino.setPlaceholderText("Código de destino")
        layout.addWidget(self.destino)

        self.resultado = QTextEdit()
        self.resultado.setReadOnly(True)
        layout.addWidget(self.resultado)

        btn_calcular = QPushButton("Calcular ruta")
        btn_calcular.clicked.connect(self.calcular_ruta)
        layout.addWidget(btn_calcular)

        btn_volver = QPushButton("Volver al menú")
        btn_volver.clicked.connect(self.volver)
        layout.addWidget(btn_volver)

        self.setLayout(layout)

    def calcular_ruta(self):
        origen = self.origen.text().strip().upper()
        destino = self.destino.text().strip().upper()
        rutas = Rutas(G)
        ruta, distancia, tiempo = rutas.camino_mas_corto(origen, destino)
        self.resultado.setText(
            f"Ruta: {' → '.join(ruta)}\nDistancia: {distancia} km\nTiempo: {tiempo} min"
        )
        self.dibujar_ruta(ruta)

    def dibujar_ruta(self, ruta):
        subgrafo = G.subgraph(ruta)
        pos = nx.spring_layout(subgrafo)
        fig, ax = plt.subplots(figsize=(8, 6))
        nx.draw(subgrafo, pos, ax=ax, with_labels=True, node_color='lightblue', edge_color='gray', node_size=800)
        path_edges = list(zip(ruta, ruta[1:]))
        nx.draw_networkx_edges(subgrafo, pos, edgelist=path_edges, edge_color='red', width=2, ax=ax)
        labels = nx.get_edge_attributes(subgrafo, 'distancia')
        nx.draw_networkx_edge_labels(subgrafo, pos, edge_labels=labels, font_size=8, ax=ax)
        canvas = Canvas(fig)
        self.layout().addWidget(canvas)

    def volver(self):
        self.close()
        self.menu.show()

from networkx.drawing.nx_pydot import graphviz_layout

from networkx.drawing.nx_pydot import graphviz_layout

class VentanaMST(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.setWindowTitle("Árbol recubridor mínimo")
        self.menu = menu

        layout_principal = QHBoxLayout()  # 🧱 Izquierda texto + grafo cabeceras | Derecha grafo ciudades

        # 📄 Panel izquierdo dividido en dos
        panel_izquierdo = QVBoxLayout()

        # 🔼 Parte superior: texto MST
        self.salida = QTextEdit()
        self.salida.setReadOnly(True)
        panel_izquierdo.addWidget(self.salida)

        # 🔽 Parte inferior: grafo MST cabeceras
        self.canvas_cabeceras = None
        self.panel_cabeceras = QVBoxLayout()
        panel_izquierdo.addLayout(self.panel_cabeceras)

        # Botón volver
        btn_volver = QPushButton("Volver al menú")
        btn_volver.clicked.connect(self.volver)
        panel_izquierdo.addWidget(btn_volver)

        layout_principal.addLayout(panel_izquierdo)

        # 🌐 Panel derecho: grafo MST ciudades principales
        self.canvas_ciudades = None
        self.panel_derecho = QVBoxLayout()
        layout_principal.addLayout(self.panel_derecho)

        self.setLayout(layout_principal)
        self.mostrar_mst()

    def mostrar_mst(self):
        cabeceras = {
            'CB','SA','CH','CQ','GU','ES','CG','HU','PB','JA','JU',
            'FL','QZ','SCQ','RE','AG','SM','CU','SO','MA','TO','ZA'
        }
        ciudades = set(G.nodes) - cabeceras
        mst_cab = MST(G).mst_para_nodos(cabeceras)
        mst_ciu = MST(G).mst_para_nodos(ciudades)

        texto = "📌 MST entre cabeceras:\n"
        for u, v, data in mst_cab.edges(data=True):
            texto += f"{u} ↔ {v} ({data['distancia']} km)\n"

        texto += "\n📌 MST entre ciudades principales:\n"
        for u, v, data in mst_ciu.edges(data=True):
            texto += f"{u} ↔ {v} ({data['distancia']} km)\n"

        self.salida.setText(texto)

        # 🔽 Grafo MST cabeceras (verde)
        pos1 = graphviz_layout(mst_cab, prog='dot')
        fig1, ax1 = plt.subplots(figsize=(5, 4))
        nx.draw(mst_cab, pos1, ax=ax1, with_labels=True, node_color='lightgreen', edge_color='gray', node_size=700)
        labels1 = nx.get_edge_attributes(mst_cab, 'distancia')
        nx.draw_networkx_edge_labels(mst_cab, pos1, edge_labels=labels1, font_size=8, ax=ax1)
        self.canvas_cabeceras = Canvas(fig1)
        self.panel_cabeceras.addWidget(self.canvas_cabeceras)

        # 🌐 Grafo MST ciudades principales (azul)
        pos2 = graphviz_layout(mst_ciu, prog='dot')
        fig2, ax2 = plt.subplots(figsize=(10, 8))
        nx.draw(mst_ciu, pos2, ax=ax2, with_labels=True, node_color='lightblue', edge_color='gray', node_size=700)
        labels2 = nx.get_edge_attributes(mst_ciu, 'distancia')
        nx.draw_networkx_edge_labels(mst_ciu, pos2, edge_labels=labels2, font_size=8, ax=ax2)
        self.canvas_ciudades = Canvas(fig2)
        self.panel_derecho.addWidget(self.canvas_ciudades)

    def volver(self):
        self.close()
        self.menu.show()


class VentanaFlujo(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.setWindowTitle("Flujo máximo")
        self.menu = menu
        layout = QVBoxLayout()

        self.salida = QTextEdit()
        self.salida.setReadOnly(True)
        layout.addWidget(self.salida)

        btn_volver = QPushButton("Volver al menú")
        btn_volver.clicked.connect(self.volver)
        layout.addWidget(btn_volver)

        self.setLayout(layout)
        self.mostrar_flujo()

    def mostrar_flujo(self):
        destinos = set(G.nodes) - {"CG"}
        flujo = FlujoVacunas(G)
        valor_total, red_total, _, _ = flujo.flujo_total_desde_origen("CG", destinos)

        texto = f"🚚 Flujo máximo total desde CG: {valor_total:.0f} unidades\n\n"
        texto += "📦 Rutas con flujo:\n"
        flujo_activo = []
        for u in red_total:
            for v in red_total[u]:
                if red_total[u][v] > 0 and v != "DESTINO_TOTAL":
                    cantidad = red_total[u][v]
                    texto += f"{u} → {v}: {cantidad:.0f} unidades\n"
                    flujo_activo.append((u, v, cantidad))

        self.salida.setText(texto)

        # Dibujar grafo dirigido del flujo
        Gflujo = nx.DiGraph()
        for u, v, cantidad in flujo_activo:
            Gflujo.add_edge(u, v, flujo=cantidad)

        pos = nx.spring_layout(Gflujo)
        fig, ax = plt.subplots(figsize=(8, 6))
        nx.draw(Gflujo, pos, ax=ax, with_labels=True, node_color='lightblue', edge_color='gray', node_size=800, arrows=True)
        etiquetas = nx.get_edge_attributes(Gflujo, 'flujo')
        nx.draw_networkx_edge_labels(Gflujo, pos, edge_labels={k: f"{v:.0f}" for k, v in etiquetas.items()}, font_size=8, ax=ax)
        canvas = Canvas(fig)
        self.layout().addWidget(canvas)

    def volver(self):
        self.close()
        self.menu.show()

def lanzar_aplicacion():
    app = QApplication([])
    ventana = VentanaMenu()
    ventana.show()
    app.exec_()
