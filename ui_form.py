# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
    QLabel, QLayout, QLineEdit, QListView,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QSpinBox, QStatusBar, QTabWidget, QTableWidget,
    QTableWidgetItem, QTreeView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(764, 562)
        self.actionMode_sombre = QAction(MainWindow)
        self.actionMode_sombre.setObjectName(u"actionMode_sombre")
        self.actionMode_sombre.setCheckable(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_4 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.horizontalLayout_2.setContentsMargins(-1, 20, 0, -1)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(300, 0))
        self.label.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_2.addWidget(self.label)

        self.nom_de_domaine = QLineEdit(self.centralwidget)
        self.nom_de_domaine.setObjectName(u"nom_de_domaine")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.nom_de_domaine.sizePolicy().hasHeightForWidth())
        self.nom_de_domaine.setSizePolicy(sizePolicy)
        self.nom_de_domaine.setMinimumSize(QSize(300, 0))
        self.nom_de_domaine.setMaximumSize(QSize(300, 16777215))

        self.horizontalLayout_2.addWidget(self.nom_de_domaine)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 20, 20, -1)
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(300, 0))
        self.label_3.setMaximumSize(QSize(300, 16777215))

        self.horizontalLayout_3.addWidget(self.label_3)

        self.debut = QSpinBox(self.centralwidget)
        self.debut.setObjectName(u"debut")
        self.debut.setMinimum(1)
        self.debut.setMaximum(65535)
        self.debut.setValue(1)

        self.horizontalLayout_3.addWidget(self.debut)

        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.fin = QSpinBox(self.centralwidget)
        self.fin.setObjectName(u"fin")
        self.fin.setMinimum(2)
        self.fin.setMaximum(65536)
        self.fin.setValue(65536)

        self.horizontalLayout_3.addWidget(self.fin)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)

        self.horizontalLayout_3.setStretch(4, 1)

        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(-1, 20, -1, -1)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout.addWidget(self.label_2)

        self.t_out = QComboBox(self.centralwidget)
        self.t_out.addItem("")
        self.t_out.addItem("")
        self.t_out.addItem("")
        self.t_out.addItem("")
        self.t_out.setObjectName(u"t_out")
        self.t_out.setMinimumSize(QSize(80, 0))
        self.t_out.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout.addWidget(self.t_out)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.horizontalLayout.setStretch(2, 1)

        self.horizontalLayout_9.addLayout(self.horizontalLayout)


        self.verticalLayout.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(45, 20, -1, 20)
        self.commencer = QPushButton(self.centralwidget)
        self.commencer.setObjectName(u"commencer")
        self.commencer.setMinimumSize(QSize(170, 0))
        self.commencer.setMaximumSize(QSize(170, 16777215))

        self.horizontalLayout_4.addWidget(self.commencer)


        self.verticalLayout.addLayout(self.horizontalLayout_4)


        self.verticalLayout_4.addLayout(self.verticalLayout)

        self.message = QLabel(self.centralwidget)
        self.message.setObjectName(u"message")
        self.message.setWordWrap(False)

        self.verticalLayout_4.addWidget(self.message)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(1, -1, -1, -1)
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setDocumentMode(True)
        self.Resultats = QWidget()
        self.Resultats.setObjectName(u"Resultats")
        self.verticalLayout_2 = QVBoxLayout(self.Resultats)
        self.verticalLayout_2.setSpacing(2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(3, 5, 3, 0)
        self.tableWidget = QTableWidget(self.Resultats)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGridStyle(Qt.PenStyle.DashLine)
        self.tableWidget.verticalHeader().setVisible(False)

        self.verticalLayout_2.addWidget(self.tableWidget)

        self.tabWidget.addTab(self.Resultats, "")
        self.informations = QWidget()
        self.informations.setObjectName(u"informations")
        self.verticalLayout_5 = QVBoxLayout(self.informations)
        self.verticalLayout_5.setSpacing(3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(3, 5, 3, 3)
        self.treeView = QTreeView(self.informations)
        self.treeView.setObjectName(u"treeView")

        self.verticalLayout_5.addWidget(self.treeView)

        self.tabWidget.addTab(self.informations, "")
        self.Messages = QWidget()
        self.Messages.setObjectName(u"Messages")
        self.verticalLayout_6 = QVBoxLayout(self.Messages)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(5, 3, 3, 3)
        self.listView = QListView(self.Messages)
        self.listView.setObjectName(u"listView")

        self.verticalLayout_6.addWidget(self.listView)

        self.tabWidget.addTab(self.Messages, "")

        self.verticalLayout_3.addWidget(self.tabWidget)


        self.verticalLayout_4.addLayout(self.verticalLayout_3)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(2, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Scanner de port", None))
        self.actionMode_sombre.setText(QCoreApplication.translate("MainWindow", u"Mode sombre", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Adresse IP ou nom de domaine:", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Rang\u00e9e des ports :                      ", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"   \u00e0   ", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Timeout:", None))
        self.t_out.setItemText(0, QCoreApplication.translate("MainWindow", u"0.05s", None))
        self.t_out.setItemText(1, QCoreApplication.translate("MainWindow", u"0.1s", None))
        self.t_out.setItemText(2, QCoreApplication.translate("MainWindow", u"0.2s", None))
        self.t_out.setItemText(3, QCoreApplication.translate("MainWindow", u"0.5s", None))

        self.commencer.setText(QCoreApplication.translate("MainWindow", u"Commencer le scan", None))
        self.message.setText("")
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Port", None))
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Service", None))
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Statut", None))
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Banni\u00e8re", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Resultats), QCoreApplication.translate("MainWindow", u"Resultats du scan", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.informations), QCoreApplication.translate("MainWindow", u"Informations supplementaires", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Messages), QCoreApplication.translate("MainWindow", u"Messages generaux", None))
    # retranslateUi

