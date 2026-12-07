# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUI_Rename.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QSizePolicy, QWidget)

class Ui_Dialog_Rename(object):
    def setupUi(self, Dialog_Rename):
        if not Dialog_Rename.objectName():
            Dialog_Rename.setObjectName(u"Dialog_Rename")
        Dialog_Rename.resize(368, 149)
        self.horizontalLayout = QHBoxLayout(Dialog_Rename)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.buttonBox = QDialogButtonBox(Dialog_Rename)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.gridLayout.addWidget(self.buttonBox, 4, 0, 1, 1)

        self.label = QLabel(Dialog_Rename)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setBold(True)
        self.label.setFont(font)

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_3 = QLabel(Dialog_Rename)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 3, 0, 1, 1)

        self.lineEdit_newName = QLineEdit(Dialog_Rename)
        self.lineEdit_newName.setObjectName(u"lineEdit_newName")

        self.gridLayout.addWidget(self.lineEdit_newName, 1, 0, 1, 1)

        self.label_2 = QLabel(Dialog_Rename)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)


        self.horizontalLayout.addLayout(self.gridLayout)


        self.retranslateUi(Dialog_Rename)
        self.buttonBox.accepted.connect(Dialog_Rename.accept)
        self.buttonBox.rejected.connect(Dialog_Rename.reject)

        QMetaObject.connectSlotsByName(Dialog_Rename)
    # setupUi

    def retranslateUi(self, Dialog_Rename):
        Dialog_Rename.setWindowTitle(QCoreApplication.translate("Dialog_Rename", u"Rename", None))
        self.label.setText(QCoreApplication.translate("Dialog_Rename", u"Please choose a new Name for the element:", None))
#if QT_CONFIG(tooltip)
        self.label_3.setToolTip(QCoreApplication.translate("Dialog_Rename", u"If a group is selected all the containing items will be regrouped. The argand diagram is automatically saved before regrouping.", None))
#endif // QT_CONFIG(tooltip)
        self.label_3.setText(QCoreApplication.translate("Dialog_Rename", u"the name will be a prefix following by an iterator.", None))
        self.lineEdit_newName.setPlaceholderText("")
        self.label_2.setText(QCoreApplication.translate("Dialog_Rename", u"If you have selected more than one Item,", None))
    # retranslateUi

