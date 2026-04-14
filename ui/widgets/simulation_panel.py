from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QDialog, QComboBox, QRadioButton, QButtonGroup
)
from PyQt6.QtCore import Qt


class SimulationPanel(QWidget):
    """Panel para controlar la simulación."""

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """Inicializa el panel de simulación."""
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Título
        title = QLabel("SIMULATION CONTROL")
        title.setStyleSheet("color: #666; font-size: 11px; font-weight: bold;")
        layout.addWidget(title)

        # Botones de control
        button_layout = QHBoxLayout()

        step_btn = QPushButton("Step Forward ⏭")
        step_btn.setStyleSheet("""
            QPushButton {
                background-color: #5cb85c;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #4cae4c;
            }
        """)

        auto_btn = QPushButton("Auto Run ▶")
        auto_btn.setStyleSheet("""
            QPushButton {
                background-color: #5cb85c;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #4cae4c;
            }
        """)

        reset_btn = QPushButton("Reset ⟲")
        reset_btn.setStyleSheet("""
            QPushButton {
                background-color: #d9534f;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c9302c;
            }
        """)

        button_layout.addWidget(step_btn)
        button_layout.addWidget(auto_btn)
        button_layout.addWidget(reset_btn)
        layout.addLayout(button_layout)