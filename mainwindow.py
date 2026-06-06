# This Python file uses the following encoding: utf-8
import sys
from scan import *
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWidgets import QHeaderView

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Scanner de ports")
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.ui.nom_de_domaine.setPlaceholderText("     192.X.X.X ou www.mondomaine.com")
        self.ui.commencer.clicked.connect(lambda x: commencer(self))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())

