import sys
from pyexpat.errors import messages

from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from layout import Ui_Dialog


class MyForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.checkButton.clicked.connect(self.check_button)
        self.show()

    def check_key(self, key):
        key = key.split("-")
        if len(key) != 3 or len(key[0]) != 1 or len(key[1]) != 1 or len(key[2]) != 1:
            raise Exception("Błędny format klucza")
        try:
            a = int(key[0], base=16)
            b = int(key[1], base=16)
            c = int(key[2], base=16)
        except ValueError:
            raise Exception("Błędny format klucza")

        return a - b == c

    def check_button(self):
        try:
            result = self.check_key(self.ui.keyEdit.text())
        except Exception as e:
            message = QMessageBox()
            message.setText(e.args[0])
            message.exec()
            return

        if result:
            message = QMessageBox()
            message.setText("Klucz prawidłowy")
            message.exec()
        if result:
            message = QMessageBox()
            message.setText("Klucz nieprawidłowy")
            message.exec()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyForm()
    sys.exit(app.exec())