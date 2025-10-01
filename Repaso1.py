# -*- coding: utf-8 -*-
import sys
from PySide6.QtWidgets import QApplication, QDialog, QLabel, QVBoxLayout
from PySide6.QtCore import Qt

class MiVentana(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ventana con etiqueta centrada")
        self.resize(400, 300)

        # Crear etiqueta
        self.label = QLabel("Texto centrado", self)
        self.label.setAlignment(Qt.AlignCenter)

        # Layout vertical
        layout = QVBoxLayout()
        layout.addWidget(self.label)

        # Asignar layout a la ventana
        self.setLayout(layout)

        # Mensaje en consola al arrancar
        print("Arrancado")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MiVentana()
    ventana.show()
    sys.exit(app.exec())
