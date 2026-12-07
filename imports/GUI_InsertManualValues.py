# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUI_InsertManualValues.ui'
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
    QDoubleSpinBox, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QSizePolicy, QWidget)

class Ui_Dialog_InsertManualValues(object):
    def setupUi(self, Dialog_InsertManualValues):
        if not Dialog_InsertManualValues.objectName():
            Dialog_InsertManualValues.setObjectName(u"Dialog_InsertManualValues")
        Dialog_InsertManualValues.resize(355, 179)
        self.horizontalLayout = QHBoxLayout(Dialog_InsertManualValues)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_pm_10 = QLabel(Dialog_InsertManualValues)
        self.label_pm_10.setObjectName(u"label_pm_10")
        self.label_pm_10.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_pm_10, 1, 2, 1, 1)

        self.label = QLabel(Dialog_InsertManualValues)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 1, 0, 1, 1)

        self.doubleSpinBox_pcErr = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_pcErr.setObjectName(u"doubleSpinBox_pcErr")
        self.doubleSpinBox_pcErr.setDecimals(4)
        self.doubleSpinBox_pcErr.setMinimum(0.001000000000000)
        self.doubleSpinBox_pcErr.setSingleStep(0.100000000000000)
        self.doubleSpinBox_pcErr.setValue(0.001000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_pcErr, 1, 3, 1, 1)

        self.doubleSpinBox_delta = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_delta.setObjectName(u"doubleSpinBox_delta")
        self.doubleSpinBox_delta.setDecimals(4)
        self.doubleSpinBox_delta.setMinimum(-99.000000000000000)
        self.doubleSpinBox_delta.setSingleStep(0.100000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_delta, 5, 1, 1, 1)

        self.doubleSpinBox_pc = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_pc.setObjectName(u"doubleSpinBox_pc")
        self.doubleSpinBox_pc.setDecimals(4)
        self.doubleSpinBox_pc.setMaximum(1.000000000000000)
        self.doubleSpinBox_pc.setSingleStep(0.100000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_pc, 1, 1, 1, 1)

        self.label_pm_8 = QLabel(Dialog_InsertManualValues)
        self.label_pm_8.setObjectName(u"label_pm_8")
        self.label_pm_8.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_pm_8, 2, 2, 1, 1)

        self.doubleSpinBox_fcErr = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_fcErr.setObjectName(u"doubleSpinBox_fcErr")
        self.doubleSpinBox_fcErr.setDecimals(4)
        self.doubleSpinBox_fcErr.setMinimum(0.001000000000000)
        self.doubleSpinBox_fcErr.setSingleStep(0.100000000000000)
        self.doubleSpinBox_fcErr.setValue(0.001000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_fcErr, 2, 3, 1, 1)

        self.label_pm_11 = QLabel(Dialog_InsertManualValues)
        self.label_pm_11.setObjectName(u"label_pm_11")
        self.label_pm_11.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_pm_11, 3, 2, 1, 1)

        self.doubleSpinBox_gammaErr = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_gammaErr.setObjectName(u"doubleSpinBox_gammaErr")
        self.doubleSpinBox_gammaErr.setDecimals(4)
        self.doubleSpinBox_gammaErr.setMinimum(0.000000000000000)
        self.doubleSpinBox_gammaErr.setSingleStep(0.100000000000000)
        self.doubleSpinBox_gammaErr.setValue(0.001000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_gammaErr, 3, 3, 1, 1)

        self.doubleSpinBox_gamma = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_gamma.setObjectName(u"doubleSpinBox_gamma")
        self.doubleSpinBox_gamma.setDecimals(4)
        self.doubleSpinBox_gamma.setMinimum(-99.000000000000000)
        self.doubleSpinBox_gamma.setSingleStep(0.100000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_gamma, 3, 1, 1, 1)

        self.label_3 = QLabel(Dialog_InsertManualValues)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 5, 0, 1, 1)

        self.doubleSpinBox_fc = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_fc.setObjectName(u"doubleSpinBox_fc")
        self.doubleSpinBox_fc.setDecimals(4)
        self.doubleSpinBox_fc.setSingleStep(0.100000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_fc, 2, 1, 1, 1)

        self.label_2 = QLabel(Dialog_InsertManualValues)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)

        self.label_4 = QLabel(Dialog_InsertManualValues)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.lineEdit_name = QLineEdit(Dialog_InsertManualValues)
        self.lineEdit_name.setObjectName(u"lineEdit_name")

        self.gridLayout.addWidget(self.lineEdit_name, 0, 1, 1, 3)

        self.label_5 = QLabel(Dialog_InsertManualValues)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 0, 0, 1, 1)

        self.buttonBox = QDialogButtonBox(Dialog_InsertManualValues)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Vertical)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.gridLayout.addWidget(self.buttonBox, 0, 4, 6, 1)

        self.label_6 = QLabel(Dialog_InsertManualValues)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 4, 0, 1, 1)

        self.doubleSpinBox_SR = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_SR.setObjectName(u"doubleSpinBox_SR")
        self.doubleSpinBox_SR.setDecimals(4)
        self.doubleSpinBox_SR.setMinimum(-99.000000000000000)
        self.doubleSpinBox_SR.setSingleStep(0.100000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_SR, 4, 1, 1, 1)

        self.doubleSpinBox_SRErr = QDoubleSpinBox(Dialog_InsertManualValues)
        self.doubleSpinBox_SRErr.setObjectName(u"doubleSpinBox_SRErr")
        self.doubleSpinBox_SRErr.setDecimals(4)
        self.doubleSpinBox_SRErr.setMinimum(-99.000000000000000)
        self.doubleSpinBox_SRErr.setSingleStep(0.100000000000000)
        self.doubleSpinBox_SRErr.setValue(0.001000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_SRErr, 4, 3, 1, 1)

        self.label_pm_12 = QLabel(Dialog_InsertManualValues)
        self.label_pm_12.setObjectName(u"label_pm_12")
        self.label_pm_12.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_pm_12, 4, 2, 1, 1)


        self.horizontalLayout.addLayout(self.gridLayout)

        QWidget.setTabOrder(self.doubleSpinBox_pc, self.doubleSpinBox_pcErr)
        QWidget.setTabOrder(self.doubleSpinBox_pcErr, self.doubleSpinBox_fc)
        QWidget.setTabOrder(self.doubleSpinBox_fc, self.doubleSpinBox_fcErr)
        QWidget.setTabOrder(self.doubleSpinBox_fcErr, self.doubleSpinBox_gamma)
        QWidget.setTabOrder(self.doubleSpinBox_gamma, self.doubleSpinBox_gammaErr)
        QWidget.setTabOrder(self.doubleSpinBox_gammaErr, self.doubleSpinBox_delta)

        self.retranslateUi(Dialog_InsertManualValues)
        self.buttonBox.accepted.connect(Dialog_InsertManualValues.accept)
        self.buttonBox.rejected.connect(Dialog_InsertManualValues.reject)

        QMetaObject.connectSlotsByName(Dialog_InsertManualValues)
    # setupUi

    def retranslateUi(self, Dialog_InsertManualValues):
        Dialog_InsertManualValues.setWindowTitle(QCoreApplication.translate("Dialog_InsertManualValues", u"Dialog", None))
        self.label_pm_10.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"\u00b1", None))
        self.label.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"Pc", None))
        self.label_pm_8.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"\u00b1", None))
        self.label_pm_11.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"\u00b1", None))
        self.label_3.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"Delta", None))
        self.label_2.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"Fc", None))
        self.label_4.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"\u03b3", None))
        self.label_5.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"Name", None))
        self.label_6.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"<html><head/><body><p>S<span style=\" vertical-align:sub;\">R</span></p></body></html>", None))
        self.label_pm_12.setText(QCoreApplication.translate("Dialog_InsertManualValues", u"\u00b1", None))
    # retranslateUi

