def get_stylesheet():
    """Retorna el stylesheet principal de la aplicación."""
    return """
    QMainWindow {
        background-color: #f8f9fa;
    }

    QMenuBar {
        background-color: #f8f9fa;
        color: #333;
        border-bottom: 1px solid #ddd;
    }

    QMenu {
        background-color: #ffffff;
        color: #333;
        border: 1px solid #ddd;
    }

    QMenu::item:selected {
        background-color: #e8f4f8;
        color: #333;
    }

    QStatusBar {
        background-color: #f8f9fa;
        color: #666;
        border-top: 1px solid #ddd;
    }

    QPushButton {
        border-radius: 4px;
        font-weight: bold;
    }

    QLabel {
        color: #333;
    }

    QPlainTextEdit, QTextEdit {
        border-radius: 4px;
        border: 1px solid #ddd;
    }

    QSplitter::handle {
        background-color: #ddd;
    }
    """