from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor, QTextCursor
from datetime import datetime


class ConsolePanel(QWidget):
    """Panel de consola para errores y mensajes."""

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """Inicializa el panel de consola."""
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Encabezado
        header_layout = QHBoxLayout()
        label = QLabel("VALIDATION ERRORS")
        label.setStyleSheet("color: #d9534f; font-size: 11px; font-weight: bold;")
        header_layout.addWidget(label)

        error_count = QLabel("3 ERRORS")
        error_count.setStyleSheet("color: #d9534f; font-size: 11px; font-weight: bold; margin-left: auto;")
        header_layout.addWidget(error_count)

        layout.addLayout(header_layout)

        # Área de texto
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setFont(QFont("Courier New", 9))
        self.console.setStyleSheet("""
            QTextEdit {
                background-color: #ffffff;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 8px;
            }
        """)
        layout.addWidget(self.console)

        # Botón para limpiar
        clear_btn = QPushButton("Clear Console")
        clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #f0f0f0;
                border: 1px solid #ddd;
                padding: 6px 12px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #e0e0e0;
            }
        """)
        clear_btn.clicked.connect(self.clear_console)
        layout.addWidget(clear_btn)

        # Agregar errores de ejemplo
        self.add_error("Unreachable state", "State 'q1' is defined but has no incoming transitions.")
        self.add_error("Missing transition", "State 'q0' is missing a transition for symbol '1' from the alphabet.")
        self.add_warning("Multiple initial states", "The provided JSON defines both 'q0' and 'q1' as initial states.")

    def add_message(self, message):
        """Agrega un mensaje al console."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.console.append(f"[{timestamp}] {message}")

    def add_error(self, title, description):
        """Agrega un error al console."""
        error_html = f"""
        <div style="background-color: #fff3cd; border-left: 4px solid #d9534f; padding: 10px; margin: 5px 0; border-radius: 4px;">
            <b style="color: #d9534f;">● {title}</b><br>
            <span style="color: #666; font-size: 12px;">{description}</span>
        </div>
        """
        self.console.insertHtml(error_html)

    def add_warning(self, title, description):
        """Agrega una advertencia al console."""
        warning_html = f"""
        <div style="background-color: #ffeaa7; border-left: 4px solid #f39c12; padding: 10px; margin: 5px 0; border-radius: 4px;">
            <b style="color: #f39c12;">⚠ {title}</b><br>
            <span style="color: #666; font-size: 12px;">{description}</span>
        </div>
        """
        self.console.insertHtml(warning_html)

    def clear_console(self):
        """Limpia la consola."""
        self.console.clear()