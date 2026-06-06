
# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QApplication, QListView
from PySide6.QtGui import QStandardItemModel, QStandardItem

# if __name__ == "__main__":
#     pass
def checkup(window):
    modele = QStandardItemModel()
    error = 1
    if (window.ui.nom_de_domaine.text()==""):
        modele.appendRow(QStandardItem("Nom de domaine inconnu"))
        error = 0
    if (int(window.ui.debut.text()) - int(window.ui.fin.text())>0):
        modele.appendRow(QStandardItem("Veuillez vous assurer que les ports sont correctement specifiées"))
        error = 0
    if ("Opération terminée" in window.ui.message.text()):
        modele.appendRow(QStandardItem(window.ui.message.text()))
    if (window.ui.tableWidget.rowCount()) == 0:
        modele.appendRow(QStandardItem("Aucun port ouvert sur l'hote, si l'hote est un hote distant, réessayez en augmentant le timeout de scan"))
    window.ui.listView.setModel(modele)
    #window.ui.tableWidget.set

    return error
