# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUI_SymbolList.ui'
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
    QHBoxLayout, QRadioButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_Dialog_SymbolList(object):
    def setupUi(self, Dialog_SymbolList):
        if not Dialog_SymbolList.objectName():
            Dialog_SymbolList.setObjectName(u"Dialog_SymbolList")
        Dialog_SymbolList.resize(223, 182)
        self.horizontalLayout = QHBoxLayout(Dialog_SymbolList)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.radioButton_o = QRadioButton(Dialog_SymbolList)
        self.radioButton_o.setObjectName(u"radioButton_o")
        self.radioButton_o.setChecked(True)

        self.verticalLayout.addWidget(self.radioButton_o)

        self.radioButton_t = QRadioButton(Dialog_SymbolList)
        self.radioButton_t.setObjectName(u"radioButton_t")

        self.verticalLayout.addWidget(self.radioButton_t)

        self.radioButton_s = QRadioButton(Dialog_SymbolList)
        self.radioButton_s.setObjectName(u"radioButton_s")

        self.verticalLayout.addWidget(self.radioButton_s)

        self.radioButton_d = QRadioButton(Dialog_SymbolList)
        self.radioButton_d.setObjectName(u"radioButton_d")

        self.verticalLayout.addWidget(self.radioButton_d)

        self.radioButton_plus = QRadioButton(Dialog_SymbolList)
        self.radioButton_plus.setObjectName(u"radioButton_plus")

        self.verticalLayout.addWidget(self.radioButton_plus)

        self.radioButton_None = QRadioButton(Dialog_SymbolList)
        self.radioButton_None.setObjectName(u"radioButton_None")

        self.verticalLayout.addWidget(self.radioButton_None)


        self.horizontalLayout.addLayout(self.verticalLayout)

        self.buttonBox = QDialogButtonBox(Dialog_SymbolList)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Vertical)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.horizontalLayout.addWidget(self.buttonBox)


        self.retranslateUi(Dialog_SymbolList)
        self.buttonBox.accepted.connect(Dialog_SymbolList.accept)
        self.buttonBox.rejected.connect(Dialog_SymbolList.reject)

        QMetaObject.connectSlotsByName(Dialog_SymbolList)
    # setupUi

    def retranslateUi(self, Dialog_SymbolList):
        Dialog_SymbolList.setWindowTitle(QCoreApplication.translate("Dialog_SymbolList", u"List of symbols", None))
        self.radioButton_o.setText(QCoreApplication.translate("Dialog_SymbolList", u"&Circle (o)", None))
        self.radioButton_t.setText(QCoreApplication.translate("Dialog_SymbolList", u"&Triangle (t)", None))
        self.radioButton_s.setText(QCoreApplication.translate("Dialog_SymbolList", u"&Square (s)", None))
        self.radioButton_d.setText(QCoreApplication.translate("Dialog_SymbolList", u"&Diamond (d)", None))
        self.radioButton_plus.setText(QCoreApplication.translate("Dialog_SymbolList", u"&Plus (+)", None))
        self.radioButton_None.setText(QCoreApplication.translate("Dialog_SymbolList", u"&None (n)", None))
    # retranslateUi

