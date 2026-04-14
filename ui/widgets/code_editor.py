from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor, QTextCursor
from PyQt6.QtWidgets import QPlainTextEdit, QApplication


class LineNumberArea(QPlainTextEdit):
    """Área de números de línea."""

    def __init__(self, editor):
        super().__init__()
        self.editor = editor
        self.setReadOnly(True)
        self.setStyleSheet("""
            QPlainTextEdit {
                background-color: #f0f0f0;
                color: #999;
                border: none;
            }
        """)
        self.update_line_numbers()
        self.editor.blockCountChanged.connect(self.update_line_numbers)

    def update_line_numbers(self):
        """Actualiza los números de línea."""
        count = self.editor.blockCount()
        line_numbers = "\n".join(str(i + 1) for i in range(count))
        self.setPlainText(line_numbers)


class CodeEditor(QWidget):
    """Editor de código con soporte para DSL de autómatas."""

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """Inicializa el editor de código."""
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Etiqueta
        label = QLabel("CODE EDITOR")
        label.setStyleSheet("color: #666; font-size: 11px; font-weight: bold;")
        layout.addWidget(label)

        # Editor de texto
        self.editor = QPlainTextEdit()
        self.editor.setFont(QFont("Courier New", 10))
        self.editor.setStyleSheet("""
            QPlainTextEdit {
                background-color: #ffffff;
                color: #333;
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 8px;
            }
        """)

        # Insertar código de ejemplo
        example_code = """DFA {
    id: "DFA_01"
    states: [q0, q1]
    alphabet: {0, 1}
    initial_state: q0
    final_states: [q1]
    transitions: [
        q0, 0 -> q0
        q0, 1 -> q1
        q1, 0 -> q1
        q1, 1 -> q1
    ]
}"""

        self.editor.setPlainText(example_code)
        layout.addWidget(self.editor)

    def get_code(self):
        """Obtiene el código del editor."""
        return self.editor.toPlainText()

    def set_code(self, code):
        """Establece el código en el editor."""
        self.editor.setPlainText(code)