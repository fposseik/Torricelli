# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUI_RemoveAll.ui'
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
    QGridLayout, QHBoxLayout, QLabel, QSizePolicy,
    QWidget)

class Ui_Dialog_RemoveAll(object):
    def setupUi(self, Dialog_RemoveAll):
        if not Dialog_RemoveAll.objectName():
            Dialog_RemoveAll.setObjectName(u"Dialog_RemoveAll")
        Dialog_RemoveAll.resize(368, 195)
        self.horizontalLayout = QHBoxLayout(Dialog_RemoveAll)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.buttonBox = QDialogButtonBox(Dialog_RemoveAll)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.No|QDialogButtonBox.Yes)
        self.buttonBox.setCenterButtons(True)

        self.gridLayout.addWidget(self.buttonBox, 2, 0, 1, 1)

        self.label = QLabel(Dialog_RemoveAll)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setBold(True)
        self.label.setFont(font)

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_3 = QLabel(Dialog_RemoveAll)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 1, 0, 1, 1)


        self.horizontalLayout.addLayout(self.gridLayout)


        self.retranslateUi(Dialog_RemoveAll)
        self.buttonBox.accepted.connect(Dialog_RemoveAll.accept)
        self.buttonBox.rejected.connect(Dialog_RemoveAll.reject)

        QMetaObject.connectSlotsByName(Dialog_RemoveAll)
    # setupUi

    def retranslateUi(self, Dialog_RemoveAll):
        Dialog_RemoveAll.setWindowTitle(QCoreApplication.translate("Dialog_RemoveAll", u"Remove all", None))
        self.label.setText(QCoreApplication.translate("Dialog_RemoveAll", u"ATTENTION!\n"
"\n"
"This will remove all elements of your list\n"
"and clear the Argand Diagram!\n"
"", None))
#if QT_CONFIG(tooltip)
        self.label_3.setToolTip(QCoreApplication.translate("Dialog_RemoveAll", u"If a group is selected all the containing items will be regrouped. The argand diagram is automatically saved before regrouping.", None))
#endif // QT_CONFIG(tooltip)
        self.label_3.setText(QCoreApplication.translate("Dialog_RemoveAll", u"\n"
"Are you sure you want to do this?\n"
"", None))
    # retranslateUi

