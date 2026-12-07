# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUI_Regroup.ui'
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

class Ui_Dialog_Regroup(object):
    def setupUi(self, Dialog_Regroup):
        if not Dialog_Regroup.objectName():
            Dialog_Regroup.setObjectName(u"Dialog_Regroup")
        Dialog_Regroup.resize(355, 149)
        self.horizontalLayout = QHBoxLayout(Dialog_Regroup)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.buttonBox = QDialogButtonBox(Dialog_Regroup)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.gridLayout.addWidget(self.buttonBox, 4, 0, 1, 1)

        self.label = QLabel(Dialog_Regroup)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setBold(True)
        self.label.setFont(font)

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_3 = QLabel(Dialog_Regroup)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 3, 0, 1, 1)

        self.lineEdit_GpNameSuffix = QLineEdit(Dialog_Regroup)
        self.lineEdit_GpNameSuffix.setObjectName(u"lineEdit_GpNameSuffix")

        self.gridLayout.addWidget(self.lineEdit_GpNameSuffix, 1, 0, 1, 1)

        self.label_2 = QLabel(Dialog_Regroup)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)


        self.horizontalLayout.addLayout(self.gridLayout)


        self.retranslateUi(Dialog_Regroup)
        self.buttonBox.accepted.connect(Dialog_Regroup.accept)
        self.buttonBox.rejected.connect(Dialog_Regroup.reject)

        QMetaObject.connectSlotsByName(Dialog_Regroup)
    # setupUi

    def retranslateUi(self, Dialog_Regroup):
        Dialog_Regroup.setWindowTitle(QCoreApplication.translate("Dialog_Regroup", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog_Regroup", u"Please choose a group name suffix:", None))
#if QT_CONFIG(tooltip)
        self.label_3.setToolTip(QCoreApplication.translate("Dialog_Regroup", u"If a group is selected all the containing items will be regrouped. The argand diagram is automatically saved before regrouping.", None))
#endif // QT_CONFIG(tooltip)
        self.label_3.setText(QCoreApplication.translate("Dialog_Regroup", u"The selected items will be regrouped by slice.", None))
        self.lineEdit_GpNameSuffix.setPlaceholderText("")
        self.label_2.setText(QCoreApplication.translate("Dialog_Regroup", u"(XX_yourGroupNameSuffix,     XX = slice Nb)", None))
    # retranslateUi

