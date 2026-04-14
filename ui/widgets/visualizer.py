from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import networkx as nx


class AutomataVisualizer(QWidget):
    """Visualizador de autómatas con representación gráfica."""

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_graph()

    def init_ui(self):
        """Inicializa el visualizador."""
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Etiqueta
        label = QLabel("AUTOMATA VISUALIZATION")
        label.setStyleSheet("color: #666; font-size: 11px; font-weight: bold;")
        layout.addWidget(label)

        # Canvas de matplotlib
        self.figure = Figure(figsize=(8, 6), dpi=100)
        self.figure.patch.set_facecolor('#f8f9fa')
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setStyleSheet("border: 1px solid #ddd; border-radius: 4px;")
        layout.addWidget(self.canvas)

    def setup_graph(self):
        """Configura el gráfico de ejemplo."""
        # Crear grafo
        G = nx.DiGraph()
        G.add_nodes_from(['q0', 'q1'])
        G.add_edge('q0', 'q0', label='0')
        G.add_edge('q0', 'q1', label='1')
        G.add_edge('q1', 'q1', label='0,1')

        # Dibujar
        self.draw_automata(G, {'q0': 'initial', 'q1': 'final'})

    def draw_automata(self, G, states_info=None):
        """Dibuja el autómata."""
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        # Layout
        pos = nx.spring_layout(G, k=2, iterations=50)

        # Dibujar nodos
        node_colors = []
        for node in G.nodes():
            if states_info and states_info.get(node) == 'initial':
                node_colors.append('#87ceeb')  # Azul claro
            elif states_info and states_info.get(node) == 'final':
                node_colors.append('#ffffff')  # Blanco
            else:
                node_colors.append('#e0e0e0')

        nx.draw_networkx_nodes(G, pos, node_color=node_colors,
                               node_size=1500, ax=ax, edgecolors='#333', linewidths=2)

        # Dibujar aristas
        nx.draw_networkx_edges(G, pos, edge_color='#666',
                               arrows=True, arrowsize=20, ax=ax,
                               connectionstyle="arc3,rad=0.1", width=2)

        # Dibujar etiquetas de nodos
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold', ax=ax)

        # Dibujar etiquetas de aristas
        edge_labels = nx.get_edge_attributes(G, 'label')
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8, ax=ax)

        ax.axis('off')
        self.canvas.draw()