# mini_app.py
import sys
from PySide6.QtWidgets import QApplication, QDialog, QLabel, QPushButton

class MyDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mi Mini-App")
        self.resize(400, 300)

        # Etiqueta
        self.label = QLabel("Texto inicial", self)
        self.label.setGeometry(150, 100, 200, 30)

        # Botón
        self.pushButton = QPushButton("Cambiar texto", self)
        self.pushButton.setGeometry(150, 150, 120, 30)
        self.pushButton.clicked.connect(self.on_button_click)

        # Mensaje al arrancar
        print("¡La aplicación ha arrancado!")

    def on_button_click(self):
        self.label.setText("¡Texto cambiado!")
        print("¡Has pulsado el botón!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = MyDialog()
    dialog.show()
    sys.exit(app.exec())
