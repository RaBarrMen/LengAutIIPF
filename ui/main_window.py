from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QMenuBar, QMenu, QTabWidget,
    QStatusBar, QSplitter
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QFont, QColor
from PyQt6.QtCore import QSettings

from ui.widgets.code_editor import CodeEditor
from ui.widgets.visualizer import AutomataVisualizer
from ui.widgets.console import ConsolePanel
from ui.widgets.simulation_panel import SimulationPanel
from ui.styles.stylesheet import get_stylesheet


class MainWindow(QMainWindow):
    """Ventana principal de la aplicación."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Editorial Automata - Simulador de Autómatas")
        self.setGeometry(100, 100, 1400, 900)

        # Cargar configuración anterior
        self.settings = QSettings("EditorialAutomata", "AutomataSimulator")
        self.restore_window_state()

        # Inicializar interfaz
        self.init_ui()
        self.apply_styles()

    def init_ui(self):
        """Inicializa los componentes de la interfaz."""
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principal
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # Crear barra de menús
        self.create_menu_bar()

        # Crear barra de herramientas superior
        toolbar_layout = self.create_toolbar()
        main_layout.addLayout(toolbar_layout)

        # Crear área de trabajo principal con splitters
        workspace = self.create_workspace()
        main_layout.addWidget(workspace)

        # Crear barra de estado
        self.create_status_bar()

    def create_menu_bar(self):
        """Crea la barra de menús."""
        menubar = self.menuBar()
        menubar.setStyleSheet("QMenuBar { background-color: #f8f9fa; }")

        # Menú FILE
        file_menu = menubar.addMenu("FILE")
        file_menu.addAction("New Project")
        file_menu.addAction("Open Project")
        file_menu.addAction("Save")
        file_menu.addAction("Save As...")
        file_menu.addSeparator()
        file_menu.addAction("Exit")

        # Menú EXPORT
        export_menu = menubar.addMenu("EXPORT")
        export_menu.addAction("Export as JSON")
        export_menu.addAction("Export as PNG")
        export_menu.addAction("Export as PDF")

        # Menú PROJECT
        project_menu = menubar.addMenu("PROJECT")
        project_menu.addAction("Project Settings")
        project_menu.addAction("Clear Workspace")

        # Menú SIMULATION
        simulation_menu = menubar.addMenu("SIMULATION")
        simulation_menu.addAction("Run Simulation")
        simulation_menu.addAction("Step Forward")
        simulation_menu.addAction("Reset")

    def create_toolbar(self):
        """Crea la barra de herramientas."""
        toolbar_layout = QHBoxLayout()

        # Workspace info
        workspace_label = QLabel("ACTIVE WORKSPACE")
        workspace_label.setStyleSheet("color: #666; font-size: 11px; font-weight: bold;")
        workspace_name = QLabel("DFA_Validation_01")
        workspace_name.setStyleSheet("color: #333; font-size: 14px; font-weight: bold;")

        workspace_info = QVBoxLayout()
        workspace_info.addWidget(workspace_label)
        workspace_info.addWidget(workspace_name)
        workspace_info.setContentsMargins(0, 0, 20, 0)

        toolbar_layout.addLayout(workspace_info)
        toolbar_layout.addStretch()

        # Botones de acción
        run_sim_btn = QPushButton("▶ RUN SIMULATION")
        run_sim_btn.setStyleSheet("""
            QPushButton {
                background-color: #f8f9fa;
                border: 1px solid #ddd;
                padding: 8px 16px;
                border-radius: 4px;
                color: #666;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #e9ecef;
            }
        """)
        run_sim_btn.clicked.connect(self.on_run_simulation)

        new_state_btn = QPushButton("+ NEW STATE")
        new_state_btn.setStyleSheet("""
            QPushButton {
                background-color: #2c5aa0;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                color: white;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1e3f6f;
            }
        """)
        new_state_btn.clicked.connect(self.on_new_state)

        toolbar_layout.addWidget(run_sim_btn)
        toolbar_layout.addWidget(new_state_btn)

        return toolbar_layout

    def create_workspace(self):
        """Crea el área de trabajo con splitters."""
        # Splitter horizontal principal
        h_splitter = QSplitter(Qt.Orientation.Horizontal)

        # Panel izquierdo: Editor de código
        self.code_editor = CodeEditor()

        # Panel derecho: Splitter vertical
        v_splitter = QSplitter(Qt.Orientation.Vertical)

        # Visualizador de autómatas
        self.visualizer = AutomataVisualizer()

        # Panel de consola de errores
        self.console = ConsolePanel()

        # Agregar visualizador y consola al splitter vertical
        v_splitter.addWidget(self.visualizer)
        v_splitter.addWidget(self.console)
        v_splitter.setStretchFactor(0, 7)
        v_splitter.setStretchFactor(1, 3)

        # Agregar editor y splitter vertical al splitter horizontal
        h_splitter.addWidget(self.code_editor)
        h_splitter.addWidget(v_splitter)
        h_splitter.setStretchFactor(0, 4)
        h_splitter.setStretchFactor(1, 6)

        return h_splitter

    def create_status_bar(self):
        """Crea la barra de estado."""
        status_bar = self.statusBar()
        status_bar.showMessage("Ready")
        status_bar.setStyleSheet("QStatusBar { background-color: #f8f9fa; color: #666; }")

    def apply_styles(self):
        """Aplica los estilos globales."""
        stylesheet = get_stylesheet()
        self.setStyleSheet(stylesheet)

    def restore_window_state(self):
        """Restaura el tamaño y posición anterior de la ventana."""
        if self.settings.contains("geometry"):
            self.restoreGeometry(self.settings.value("geometry"))
        if self.settings.contains("windowState"):
            self.restoreState(self.settings.value("windowState"))

    def closeEvent(self, event):
        """Guarda el estado de la ventana al cerrar."""
        self.settings.setValue("geometry", self.saveGeometry())
        self.settings.setValue("windowState", self.saveState())
        event.accept()

    def on_run_simulation(self):
        """Maneja el evento de ejecución de simulación."""
        self.console.add_message("▶ Iniciando simulación...")
        # Aquí se conectará con la lógica de simulación

    def on_new_state(self):
        """Maneja la creación de un nuevo estado."""
        self.console.add_message("+ Nuevo estado creado")
        # Aquí se conectará con la lógica de autómatas