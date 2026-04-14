import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow


def main():
    """Inicializa y ejecuta la aplicación."""
    app = QApplication(sys.argv)

    # Establecer estilo de la aplicación
    app.setStyle('Fusion')

    # Crear y mostrar ventana principal
    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()