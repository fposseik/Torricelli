# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GUI_MainWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QAbstractItemView, QAbstractSpinBox, QApplication, QButtonGroup,
    QCheckBox, QComboBox, QDoubleSpinBox, QFrame,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLayout, QLineEdit, QMainWindow, QPushButton,
    QRadioButton, QSizePolicy, QSlider, QSpacerItem,
    QSpinBox, QSplitter, QStatusBar, QTabWidget,
    QTextEdit, QToolBox, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1232, 820)
        font = QFont()
        font.setPointSize(9)
        MainWindow.setFont(font)
        self.actionQuit = QAction(MainWindow)
        self.actionQuit.setObjectName(u"actionQuit")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_131 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_131.setObjectName(u"verticalLayout_131")
        self.horizontalLayout_189 = QHBoxLayout()
        self.horizontalLayout_189.setObjectName(u"horizontalLayout_189")
        self.label_39 = QLabel(self.centralwidget)
        self.label_39.setObjectName(u"label_39")

        self.horizontalLayout_189.addWidget(self.label_39)

        self.LineEdit_CurrentWorkingDirectory = QLineEdit(self.centralwidget)
        self.LineEdit_CurrentWorkingDirectory.setObjectName(u"LineEdit_CurrentWorkingDirectory")
        self.LineEdit_CurrentWorkingDirectory.setReadOnly(True)

        self.horizontalLayout_189.addWidget(self.LineEdit_CurrentWorkingDirectory)

        self.button_CurrentWorkingDirectory = QPushButton(self.centralwidget)
        self.button_CurrentWorkingDirectory.setObjectName(u"button_CurrentWorkingDirectory")

        self.horizontalLayout_189.addWidget(self.button_CurrentWorkingDirectory)

        self.horizontalLayout_189.setStretch(1, 20)

        self.verticalLayout_131.addLayout(self.horizontalLayout_189)

        self.tab_Main = QTabWidget(self.centralwidget)
        self.tab_Main.setObjectName(u"tab_Main")
        self.tab_Main.setEnabled(True)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.tab_Main.sizePolicy().hasHeightForWidth())
        self.tab_Main.setSizePolicy(sizePolicy)
        self.tab_Main.setMinimumSize(QSize(0, 20))
        self.tab_Main.setFont(font)
        self.tab_Main.setTabPosition(QTabWidget.North)
        self.tab_Main.setTabShape(QTabWidget.Rounded)
        self.tab_Ideal_Refl = QWidget()
        self.tab_Ideal_Refl.setObjectName(u"tab_Ideal_Refl")
        self.horizontalLayout_5 = QHBoxLayout(self.tab_Ideal_Refl)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_DCM_a = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_a.setObjectName(u"label_DCM_a")

        self.gridLayout.addWidget(self.label_DCM_a, 7, 1, 1, 1)

        self.label_13 = QLabel(self.tab_Ideal_Refl)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_13, 10, 0, 1, 1)

        self.label_FHbar_sample = QLabel(self.tab_Ideal_Refl)
        self.label_FHbar_sample.setObjectName(u"label_FHbar_sample")
        self.label_FHbar_sample.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_FHbar_sample, 19, 3, 1, 2)

        self.label_7 = QLabel(self.tab_Ideal_Refl)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_7, 13, 0, 1, 1)

        self.radioButton_Sample_Compound = QRadioButton(self.tab_Ideal_Refl)
        self.buttonGroup = QButtonGroup(MainWindow)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.radioButton_Sample_Compound)
        self.radioButton_Sample_Compound.setObjectName(u"radioButton_Sample_Compound")

        self.gridLayout.addWidget(self.radioButton_Sample_Compound, 3, 4, 1, 1)

        self.label_40 = QLabel(self.tab_Ideal_Refl)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_40, 18, 0, 1, 1)

        self.label_42 = QLabel(self.tab_Ideal_Refl)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_42, 15, 0, 2, 1)

        self.label_FH_sample = QLabel(self.tab_Ideal_Refl)
        self.label_FH_sample.setObjectName(u"label_FH_sample")
        self.label_FH_sample.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_FH_sample, 18, 3, 1, 2)

        self.label_8 = QLabel(self.tab_Ideal_Refl)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_8, 5, 0, 1, 1)

        self.comboBox_DCM_DWMethod = QComboBox(self.tab_Ideal_Refl)
        self.comboBox_DCM_DWMethod.setObjectName(u"comboBox_DCM_DWMethod")

        self.gridLayout.addWidget(self.comboBox_DCM_DWMethod, 12, 1, 1, 1)

        self.label_FHbar_DCM = QLabel(self.tab_Ideal_Refl)
        self.label_FHbar_DCM.setObjectName(u"label_FHbar_DCM")
        self.label_FHbar_DCM.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_FHbar_DCM, 19, 1, 1, 1)

        self.label_Sample_Compound_Structure = QLabel(self.tab_Ideal_Refl)
        self.label_Sample_Compound_Structure.setObjectName(u"label_Sample_Compound_Structure")

        self.gridLayout.addWidget(self.label_Sample_Compound_Structure, 5, 4, 1, 1)

        self.comboBox_Sample_Elemental_Element = QComboBox(self.tab_Ideal_Refl)
        self.comboBox_Sample_Elemental_Element.setObjectName(u"comboBox_Sample_Elemental_Element")

        self.gridLayout.addWidget(self.comboBox_Sample_Elemental_Element, 4, 3, 1, 1)

        self.label_DCM_Structure = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_Structure.setObjectName(u"label_DCM_Structure")

        self.gridLayout.addWidget(self.label_DCM_Structure, 5, 1, 1, 1)

        self.label_30 = QLabel(self.tab_Ideal_Refl)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_30, 9, 0, 1, 1)

        self.pushButton_editDCM = QPushButton(self.tab_Ideal_Refl)
        self.pushButton_editDCM.setObjectName(u"pushButton_editDCM")
        font1 = QFont()
        font1.setPointSize(8)
        self.pushButton_editDCM.setFont(font1)

        self.gridLayout.addWidget(self.pushButton_editDCM, 3, 1, 1, 1)

        self.label_F0_DCM = QLabel(self.tab_Ideal_Refl)
        self.label_F0_DCM.setObjectName(u"label_F0_DCM")
        self.label_F0_DCM.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_F0_DCM, 17, 1, 1, 1)

        self.label_47 = QLabel(self.tab_Ideal_Refl)
        self.label_47.setObjectName(u"label_47")
        self.label_47.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_47, 7, 0, 1, 1)

        self.comboBox_DCM_Element = QComboBox(self.tab_Ideal_Refl)
        self.comboBox_DCM_Element.setObjectName(u"comboBox_DCM_Element")
        self.comboBox_DCM_Element.setEnabled(False)

        self.gridLayout.addWidget(self.comboBox_DCM_Element, 4, 1, 1, 1)

        self.label_DCM_c = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_c.setObjectName(u"label_DCM_c")

        self.gridLayout.addWidget(self.label_DCM_c, 9, 1, 1, 1)

        self.label_Elemental_b = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_b.setObjectName(u"label_Elemental_b")

        self.gridLayout.addWidget(self.label_Elemental_b, 8, 3, 1, 1)

        self.label_49 = QLabel(self.tab_Ideal_Refl)
        self.label_49.setObjectName(u"label_49")
        self.label_49.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_49, 8, 0, 1, 1)

        self.label_dhkl_DCM = QLabel(self.tab_Ideal_Refl)
        self.label_dhkl_DCM.setObjectName(u"label_dhkl_DCM")
        self.label_dhkl_DCM.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_dhkl_DCM, 20, 1, 1, 1)

        self.doubleSpinBox_Sample_Compound_Temperature = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_Sample_Compound_Temperature.setObjectName(u"doubleSpinBox_Sample_Compound_Temperature")
        self.doubleSpinBox_Sample_Compound_Temperature.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_Sample_Compound_Temperature.setDecimals(1)
        self.doubleSpinBox_Sample_Compound_Temperature.setMaximum(5000.000000000000000)
        self.doubleSpinBox_Sample_Compound_Temperature.setValue(300.000000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_Sample_Compound_Temperature, 13, 4, 1, 1)

        self.label_F0_sample = QLabel(self.tab_Ideal_Refl)
        self.label_F0_sample.setObjectName(u"label_F0_sample")
        self.label_F0_sample.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_F0_sample, 17, 3, 1, 2)

        self.label_Compound_c = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_c.setObjectName(u"label_Compound_c")

        self.gridLayout.addWidget(self.label_Compound_c, 9, 4, 1, 1)

        self.comboBox_Sample_Compound_DWMethod = QComboBox(self.tab_Ideal_Refl)
        self.comboBox_Sample_Compound_DWMethod.setObjectName(u"comboBox_Sample_Compound_DWMethod")

        self.gridLayout.addWidget(self.comboBox_Sample_Compound_DWMethod, 12, 4, 1, 1)

        self.label_DCM_b = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_b.setObjectName(u"label_DCM_b")

        self.gridLayout.addWidget(self.label_DCM_b, 8, 1, 1, 1)

        self.label_38 = QLabel(self.tab_Ideal_Refl)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_38, 19, 0, 1, 1)

        self.label_48 = QLabel(self.tab_Ideal_Refl)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_48, 21, 0, 1, 1)

        self.doubleSpinBox_Sample_Elemental_Temperature = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_Sample_Elemental_Temperature.setObjectName(u"doubleSpinBox_Sample_Elemental_Temperature")
        self.doubleSpinBox_Sample_Elemental_Temperature.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_Sample_Elemental_Temperature.setDecimals(1)
        self.doubleSpinBox_Sample_Elemental_Temperature.setMaximum(5000.000000000000000)
        self.doubleSpinBox_Sample_Elemental_Temperature.setValue(300.000000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_Sample_Elemental_Temperature, 13, 3, 1, 1)

        self.label_43 = QLabel(self.tab_Ideal_Refl)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_43, 12, 0, 1, 1)

        self.label_DW_sample_B = QLabel(self.tab_Ideal_Refl)
        self.label_DW_sample_B.setObjectName(u"label_DW_sample_B")
        self.label_DW_sample_B.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_DW_sample_B, 16, 4, 1, 1)

        self.label_45 = QLabel(self.tab_Ideal_Refl)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_45, 17, 0, 1, 1)

        self.label_EB_sample = QLabel(self.tab_Ideal_Refl)
        self.label_EB_sample.setObjectName(u"label_EB_sample")
        self.label_EB_sample.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_EB_sample, 21, 3, 1, 2)

        self.label_Elemental_c = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_c.setObjectName(u"label_Elemental_c")

        self.gridLayout.addWidget(self.label_Elemental_c, 9, 3, 1, 1)

        self.label = QLabel(self.tab_Ideal_Refl)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label, 4, 0, 1, 1)

        self.radioButton_Sample_Elemental = QRadioButton(self.tab_Ideal_Refl)
        self.buttonGroup.addButton(self.radioButton_Sample_Elemental)
        self.radioButton_Sample_Elemental.setObjectName(u"radioButton_Sample_Elemental")
        self.radioButton_Sample_Elemental.setChecked(True)

        self.gridLayout.addWidget(self.radioButton_Sample_Elemental, 3, 3, 1, 1)

        self.label_Compound_a = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_a.setObjectName(u"label_Compound_a")

        self.gridLayout.addWidget(self.label_Compound_a, 7, 4, 1, 1)

        self.label_Compound_b = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_b.setObjectName(u"label_Compound_b")

        self.gridLayout.addWidget(self.label_Compound_b, 8, 4, 1, 1)

        self.label_DW_sample_A = QLabel(self.tab_Ideal_Refl)
        self.label_DW_sample_A.setObjectName(u"label_DW_sample_A")
        self.label_DW_sample_A.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_DW_sample_A, 15, 4, 1, 1)

        self.label_Elemental_a = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_a.setObjectName(u"label_Elemental_a")

        self.gridLayout.addWidget(self.label_Elemental_a, 7, 3, 1, 1)

        self.label_CheckedValue = QLabel(self.tab_Ideal_Refl)
        self.label_CheckedValue.setObjectName(u"label_CheckedValue")
        self.label_CheckedValue.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_CheckedValue, 11, 0, 1, 1)

        self.label_DCM_CheckedValue = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_CheckedValue.setObjectName(u"label_DCM_CheckedValue")
        font2 = QFont()
        font2.setBold(False)
        self.label_DCM_CheckedValue.setFont(font2)
        self.label_DCM_CheckedValue.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_DCM_CheckedValue, 11, 1, 1, 1)

        self.label_Elemental_CheckedValue = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_CheckedValue.setObjectName(u"label_Elemental_CheckedValue")
        self.label_Elemental_CheckedValue.setFont(font2)
        self.label_Elemental_CheckedValue.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_Elemental_CheckedValue, 11, 3, 1, 1)

        self.label_Compound_CheckedValue = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_CheckedValue.setObjectName(u"label_Compound_CheckedValue")
        self.label_Compound_CheckedValue.setFont(font2)
        self.label_Compound_CheckedValue.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_Compound_CheckedValue, 11, 4, 1, 1)

        self.comboBox_Sample_Compound_Element = QComboBox(self.tab_Ideal_Refl)
        self.comboBox_Sample_Compound_Element.setObjectName(u"comboBox_Sample_Compound_Element")

        self.gridLayout.addWidget(self.comboBox_Sample_Compound_Element, 4, 4, 1, 1)

        self.label_50 = QLabel(self.tab_Ideal_Refl)
        self.label_50.setObjectName(u"label_50")
        font3 = QFont()
        font3.setBold(True)
        self.label_50.setFont(font3)
        self.label_50.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_50, 0, 3, 1, 2)

        self.label_Sample_Elemental_Structure = QLabel(self.tab_Ideal_Refl)
        self.label_Sample_Elemental_Structure.setObjectName(u"label_Sample_Elemental_Structure")

        self.gridLayout.addWidget(self.label_Sample_Elemental_Structure, 5, 3, 1, 1)

        self.comboBox_Sample_Elemental_DWMethod = QComboBox(self.tab_Ideal_Refl)
        self.comboBox_Sample_Elemental_DWMethod.setObjectName(u"comboBox_Sample_Elemental_DWMethod")

        self.gridLayout.addWidget(self.comboBox_Sample_Elemental_DWMethod, 12, 3, 1, 1)

        self.doubleSpinBox_DCM_Temperature = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_DCM_Temperature.setObjectName(u"doubleSpinBox_DCM_Temperature")
        self.doubleSpinBox_DCM_Temperature.setEnabled(False)
        self.doubleSpinBox_DCM_Temperature.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_DCM_Temperature.setDecimals(1)
        self.doubleSpinBox_DCM_Temperature.setMaximum(5000.000000000000000)
        self.doubleSpinBox_DCM_Temperature.setValue(77.000000000000000)

        self.gridLayout.addWidget(self.doubleSpinBox_DCM_Temperature, 13, 1, 1, 1)

        self.label_FH_DCM = QLabel(self.tab_Ideal_Refl)
        self.label_FH_DCM.setObjectName(u"label_FH_DCM")
        self.label_FH_DCM.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_FH_DCM, 18, 1, 1, 1)

        self.label_52 = QLabel(self.tab_Ideal_Refl)
        self.label_52.setObjectName(u"label_52")
        self.label_52.setFont(font3)
        self.label_52.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_52, 0, 1, 1, 1)

        self.label_DW_sample = QLabel(self.tab_Ideal_Refl)
        self.label_DW_sample.setObjectName(u"label_DW_sample")
        self.label_DW_sample.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_DW_sample, 15, 3, 2, 1)

        self.label_53 = QLabel(self.tab_Ideal_Refl)
        self.label_53.setObjectName(u"label_53")
        self.label_53.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_53, 20, 0, 1, 1)

        self.label_dhkl_sample = QLabel(self.tab_Ideal_Refl)
        self.label_dhkl_sample.setObjectName(u"label_dhkl_sample")
        self.label_dhkl_sample.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_dhkl_sample, 20, 3, 1, 2)

        self.label_DW_DCM_A = QLabel(self.tab_Ideal_Refl)
        self.label_DW_DCM_A.setObjectName(u"label_DW_DCM_A")
        self.label_DW_DCM_A.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_DW_DCM_A, 15, 1, 2, 1)

        self.label_55 = QLabel(self.tab_Ideal_Refl)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_55, 6, 0, 1, 1)

        self.label_DCM_Type = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_Type.setObjectName(u"label_DCM_Type")

        self.gridLayout.addWidget(self.label_DCM_Type, 6, 1, 1, 1)

        self.label_Sample_Elemental_Type = QLabel(self.tab_Ideal_Refl)
        self.label_Sample_Elemental_Type.setObjectName(u"label_Sample_Elemental_Type")

        self.gridLayout.addWidget(self.label_Sample_Elemental_Type, 6, 3, 1, 1)

        self.label_Sample_Compound_Type = QLabel(self.tab_Ideal_Refl)
        self.label_Sample_Compound_Type.setObjectName(u"label_Sample_Compound_Type")

        self.gridLayout.addWidget(self.label_Sample_Compound_Type, 6, 4, 1, 1)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_Elemental_alpha = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_alpha.setObjectName(u"label_Elemental_alpha")

        self.horizontalLayout_17.addWidget(self.label_Elemental_alpha)

        self.label_Elemental_beta = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_beta.setObjectName(u"label_Elemental_beta")

        self.horizontalLayout_17.addWidget(self.label_Elemental_beta)

        self.label_Elemental_gamma = QLabel(self.tab_Ideal_Refl)
        self.label_Elemental_gamma.setObjectName(u"label_Elemental_gamma")

        self.horizontalLayout_17.addWidget(self.label_Elemental_gamma)


        self.gridLayout.addLayout(self.horizontalLayout_17, 10, 3, 1, 1)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.doubleSpinBox_sample_miscut = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_sample_miscut.setObjectName(u"doubleSpinBox_sample_miscut")
        self.doubleSpinBox_sample_miscut.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_sample_miscut.setDecimals(2)
        self.doubleSpinBox_sample_miscut.setMinimum(-90.000000000000000)
        self.doubleSpinBox_sample_miscut.setMaximum(90.000000000000000)
        self.doubleSpinBox_sample_miscut.setSingleStep(0.100000000000000)
        self.doubleSpinBox_sample_miscut.setValue(0.000000000000000)

        self.horizontalLayout_20.addWidget(self.doubleSpinBox_sample_miscut)

        self.doubleSpinBox_b_cr = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_b_cr.setObjectName(u"doubleSpinBox_b_cr")
        self.doubleSpinBox_b_cr.setEnabled(True)
        self.doubleSpinBox_b_cr.setFrame(False)
        self.doubleSpinBox_b_cr.setAlignment(Qt.AlignCenter)
        self.doubleSpinBox_b_cr.setReadOnly(True)
        self.doubleSpinBox_b_cr.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_b_cr.setDecimals(4)
        self.doubleSpinBox_b_cr.setMinimum(-99.000000000000000)
        self.doubleSpinBox_b_cr.setMaximum(0.000000000000000)
        self.doubleSpinBox_b_cr.setSingleStep(0.100000000000000)
        self.doubleSpinBox_b_cr.setValue(-99.000000000000000)

        self.horizontalLayout_20.addWidget(self.doubleSpinBox_b_cr)

        self.line_8 = QFrame(self.tab_Ideal_Refl)
        self.line_8.setObjectName(u"line_8")
        self.line_8.setFrameShape(QFrame.Shape.VLine)
        self.line_8.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout_20.addWidget(self.line_8)

        self.doubleSpinBox_sample_deviation_NI = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_sample_deviation_NI.setObjectName(u"doubleSpinBox_sample_deviation_NI")
        self.doubleSpinBox_sample_deviation_NI.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_sample_deviation_NI.setDecimals(2)
        self.doubleSpinBox_sample_deviation_NI.setMinimum(-90.000000000000000)
        self.doubleSpinBox_sample_deviation_NI.setMaximum(90.000000000000000)
        self.doubleSpinBox_sample_deviation_NI.setSingleStep(0.100000000000000)
        self.doubleSpinBox_sample_deviation_NI.setValue(3.500000000000000)

        self.horizontalLayout_20.addWidget(self.doubleSpinBox_sample_deviation_NI)

        self.doubleSpinBox_theta = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_theta.setObjectName(u"doubleSpinBox_theta")
        self.doubleSpinBox_theta.setEnabled(True)
        self.doubleSpinBox_theta.setFrame(False)
        self.doubleSpinBox_theta.setReadOnly(True)
        self.doubleSpinBox_theta.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_theta.setMinimum(-180.000000000000000)
        self.doubleSpinBox_theta.setMaximum(180.000000000000000)
        self.doubleSpinBox_theta.setValue(-180.000000000000000)

        self.horizontalLayout_20.addWidget(self.doubleSpinBox_theta)


        self.gridLayout.addLayout(self.horizontalLayout_20, 2, 3, 1, 2)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.spinBox_DCM_h = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_DCM_h.setObjectName(u"spinBox_DCM_h")
        self.spinBox_DCM_h.setEnabled(False)
        self.spinBox_DCM_h.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_DCM_h.setMinimum(-99)
        self.spinBox_DCM_h.setValue(1)

        self.horizontalLayout_12.addWidget(self.spinBox_DCM_h)

        self.spinBox_DCM_k = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_DCM_k.setObjectName(u"spinBox_DCM_k")
        self.spinBox_DCM_k.setEnabled(False)
        self.spinBox_DCM_k.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_DCM_k.setMinimum(-99)
        self.spinBox_DCM_k.setValue(1)

        self.horizontalLayout_12.addWidget(self.spinBox_DCM_k)

        self.label_DCM_i = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_i.setObjectName(u"label_DCM_i")
        self.label_DCM_i.setEnabled(False)
        self.label_DCM_i.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_12.addWidget(self.label_DCM_i)

        self.spinBox_DCM_l = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_DCM_l.setObjectName(u"spinBox_DCM_l")
        self.spinBox_DCM_l.setEnabled(False)
        self.spinBox_DCM_l.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_DCM_l.setMinimum(-99)
        self.spinBox_DCM_l.setValue(1)

        self.horizontalLayout_12.addWidget(self.spinBox_DCM_l)


        self.gridLayout.addLayout(self.horizontalLayout_12, 14, 1, 1, 1)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_Compound_alpha = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_alpha.setObjectName(u"label_Compound_alpha")

        self.horizontalLayout_18.addWidget(self.label_Compound_alpha)

        self.label_Compound_beta = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_beta.setObjectName(u"label_Compound_beta")

        self.horizontalLayout_18.addWidget(self.label_Compound_beta)

        self.label_Compound_gamma = QLabel(self.tab_Ideal_Refl)
        self.label_Compound_gamma.setObjectName(u"label_Compound_gamma")

        self.horizontalLayout_18.addWidget(self.label_Compound_gamma)


        self.gridLayout.addLayout(self.horizontalLayout_18, 10, 4, 1, 1)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.spinBox_Sample_Elemental_h = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_Sample_Elemental_h.setObjectName(u"spinBox_Sample_Elemental_h")
        self.spinBox_Sample_Elemental_h.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_Sample_Elemental_h.setMinimum(-99)
        self.spinBox_Sample_Elemental_h.setValue(1)

        self.horizontalLayout_14.addWidget(self.spinBox_Sample_Elemental_h)

        self.spinBox_Sample_Elemental_k = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_Sample_Elemental_k.setObjectName(u"spinBox_Sample_Elemental_k")
        self.spinBox_Sample_Elemental_k.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_Sample_Elemental_k.setMinimum(-99)
        self.spinBox_Sample_Elemental_k.setValue(1)

        self.horizontalLayout_14.addWidget(self.spinBox_Sample_Elemental_k)

        self.label_Sample_Elemental_i = QLabel(self.tab_Ideal_Refl)
        self.label_Sample_Elemental_i.setObjectName(u"label_Sample_Elemental_i")
        self.label_Sample_Elemental_i.setEnabled(True)
        self.label_Sample_Elemental_i.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_14.addWidget(self.label_Sample_Elemental_i)

        self.spinBox_Sample_Elemental_l = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_Sample_Elemental_l.setObjectName(u"spinBox_Sample_Elemental_l")
        self.spinBox_Sample_Elemental_l.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_Sample_Elemental_l.setMinimum(-99)
        self.spinBox_Sample_Elemental_l.setValue(1)

        self.horizontalLayout_14.addWidget(self.spinBox_Sample_Elemental_l)


        self.gridLayout.addLayout(self.horizontalLayout_14, 14, 3, 1, 1)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.spinBox_Sample_Compound_h = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_Sample_Compound_h.setObjectName(u"spinBox_Sample_Compound_h")
        self.spinBox_Sample_Compound_h.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_Sample_Compound_h.setMinimum(-99)
        self.spinBox_Sample_Compound_h.setValue(0)

        self.horizontalLayout_15.addWidget(self.spinBox_Sample_Compound_h)

        self.spinBox_Sample_Compound_k = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_Sample_Compound_k.setObjectName(u"spinBox_Sample_Compound_k")
        self.spinBox_Sample_Compound_k.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_Sample_Compound_k.setMinimum(-99)
        self.spinBox_Sample_Compound_k.setValue(0)

        self.horizontalLayout_15.addWidget(self.spinBox_Sample_Compound_k)

        self.label_Sample_Compound_i = QLabel(self.tab_Ideal_Refl)
        self.label_Sample_Compound_i.setObjectName(u"label_Sample_Compound_i")
        self.label_Sample_Compound_i.setEnabled(True)
        self.label_Sample_Compound_i.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_15.addWidget(self.label_Sample_Compound_i)

        self.spinBox_Sample_Compound_l = QSpinBox(self.tab_Ideal_Refl)
        self.spinBox_Sample_Compound_l.setObjectName(u"spinBox_Sample_Compound_l")
        self.spinBox_Sample_Compound_l.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_Sample_Compound_l.setMinimum(-99)
        self.spinBox_Sample_Compound_l.setValue(6)

        self.horizontalLayout_15.addWidget(self.spinBox_Sample_Compound_l)


        self.gridLayout.addLayout(self.horizontalLayout_15, 14, 4, 1, 1)

        self.label_57 = QLabel(self.tab_Ideal_Refl)
        self.label_57.setObjectName(u"label_57")
        self.label_57.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.label_57, 14, 0, 1, 1)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_DCM_alpha = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_alpha.setObjectName(u"label_DCM_alpha")

        self.horizontalLayout_16.addWidget(self.label_DCM_alpha)

        self.label_DCM_beta = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_beta.setObjectName(u"label_DCM_beta")

        self.horizontalLayout_16.addWidget(self.label_DCM_beta)

        self.label_DCM_gamma = QLabel(self.tab_Ideal_Refl)
        self.label_DCM_gamma.setObjectName(u"label_DCM_gamma")

        self.horizontalLayout_16.addWidget(self.label_DCM_gamma)


        self.gridLayout.addLayout(self.horizontalLayout_16, 10, 1, 1, 1)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalSpacer_13 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_22.addItem(self.horizontalSpacer_13)

        self.radioButton_sigma_pol_light = QRadioButton(self.tab_Ideal_Refl)
        self.buttonGroup_2 = QButtonGroup(MainWindow)
        self.buttonGroup_2.setObjectName(u"buttonGroup_2")
        self.buttonGroup_2.addButton(self.radioButton_sigma_pol_light)
        self.radioButton_sigma_pol_light.setObjectName(u"radioButton_sigma_pol_light")
        self.radioButton_sigma_pol_light.setChecked(False)

        self.horizontalLayout_22.addWidget(self.radioButton_sigma_pol_light)

        self.radioButton_pi_pol_light = QRadioButton(self.tab_Ideal_Refl)
        self.buttonGroup_2.addButton(self.radioButton_pi_pol_light)
        self.radioButton_pi_pol_light.setObjectName(u"radioButton_pi_pol_light")
        self.radioButton_pi_pol_light.setChecked(True)

        self.horizontalLayout_22.addWidget(self.radioButton_pi_pol_light)

        self.label_29 = QLabel(self.tab_Ideal_Refl)
        self.label_29.setObjectName(u"label_29")

        self.horizontalLayout_22.addWidget(self.label_29)

        self.doubleSpinBox_sample_P_Refl = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_sample_P_Refl.setObjectName(u"doubleSpinBox_sample_P_Refl")
        self.doubleSpinBox_sample_P_Refl.setFrame(False)
        self.doubleSpinBox_sample_P_Refl.setReadOnly(True)
        self.doubleSpinBox_sample_P_Refl.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_sample_P_Refl.setDecimals(4)
        self.doubleSpinBox_sample_P_Refl.setMinimum(-99.989999999999995)
        self.doubleSpinBox_sample_P_Refl.setSingleStep(0.100000000000000)
        self.doubleSpinBox_sample_P_Refl.setValue(-99.000000000000000)

        self.horizontalLayout_22.addWidget(self.doubleSpinBox_sample_P_Refl)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_22.addItem(self.horizontalSpacer_6)


        self.gridLayout.addLayout(self.horizontalLayout_22, 1, 3, 1, 2)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.label_33 = QLabel(self.tab_Ideal_Refl)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_19.addWidget(self.label_33)

        self.doubleSpinBox_b_mo = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_b_mo.setObjectName(u"doubleSpinBox_b_mo")
        self.doubleSpinBox_b_mo.setEnabled(False)
        self.doubleSpinBox_b_mo.setFrame(False)
        self.doubleSpinBox_b_mo.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_b_mo.setDecimals(4)
        self.doubleSpinBox_b_mo.setMinimum(-3.000000000000000)
        self.doubleSpinBox_b_mo.setMaximum(3.000000000000000)
        self.doubleSpinBox_b_mo.setSingleStep(0.100000000000000)
        self.doubleSpinBox_b_mo.setValue(-1.000000000000000)

        self.horizontalLayout_19.addWidget(self.doubleSpinBox_b_mo)

        self.label_51 = QLabel(self.tab_Ideal_Refl)
        self.label_51.setObjectName(u"label_51")

        self.horizontalLayout_19.addWidget(self.label_51)


        self.gridLayout.addLayout(self.horizontalLayout_19, 2, 1, 1, 1)

        self.pushButton_calculateAllStructureFactors = QPushButton(self.tab_Ideal_Refl)
        self.pushButton_calculateAllStructureFactors.setObjectName(u"pushButton_calculateAllStructureFactors")
        font4 = QFont()
        font4.setPointSize(15)
        font4.setBold(True)
        self.pushButton_calculateAllStructureFactors.setFont(font4)

        self.gridLayout.addWidget(self.pushButton_calculateAllStructureFactors, 22, 1, 1, 4)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_theoReflRange = QLabel(self.tab_Ideal_Refl)
        self.label_theoReflRange.setObjectName(u"label_theoReflRange")
        self.label_theoReflRange.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.verticalLayout.addWidget(self.label_theoReflRange)

        self.doubleSpinBox_theoReflRange = QDoubleSpinBox(self.tab_Ideal_Refl)
        self.doubleSpinBox_theoReflRange.setObjectName(u"doubleSpinBox_theoReflRange")
        self.doubleSpinBox_theoReflRange.setWrapping(False)
        self.doubleSpinBox_theoReflRange.setFrame(True)
        self.doubleSpinBox_theoReflRange.setAlignment(Qt.AlignCenter)
        self.doubleSpinBox_theoReflRange.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_theoReflRange.setDecimals(1)
        self.doubleSpinBox_theoReflRange.setMinimum(1.000000000000000)
        self.doubleSpinBox_theoReflRange.setSingleStep(0.500000000000000)
        self.doubleSpinBox_theoReflRange.setValue(10.000000000000000)

        self.verticalLayout.addWidget(self.doubleSpinBox_theoReflRange)


        self.gridLayout.addLayout(self.verticalLayout, 22, 0, 1, 1)

        self.line_4 = QFrame(self.tab_Ideal_Refl)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.Shape.VLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout.addWidget(self.line_4, 0, 2, 22, 1)

        self.label_31 = QLabel(self.tab_Ideal_Refl)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_31, 1, 1, 1, 1)

        self.gridLayout.setColumnStretch(0, 1)

        self.horizontalLayout_5.addLayout(self.gridLayout)

        self.verticalLayout_idealReflec = QVBoxLayout()
        self.verticalLayout_idealReflec.setObjectName(u"verticalLayout_idealReflec")

        self.horizontalLayout_5.addLayout(self.verticalLayout_idealReflec)

        self.horizontalLayout_5.setStretch(0, 1)
        self.horizontalLayout_5.setStretch(1, 3)
        self.tab_Main.addTab(self.tab_Ideal_Refl, "")
        self.tab_Import = QWidget()
        self.tab_Import.setObjectName(u"tab_Import")
        self.horizontalLayout_2 = QHBoxLayout(self.tab_Import)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.gridLayout_12 = QGridLayout()
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.checkBox_AngularModeToggle = QCheckBox(self.tab_Import)
        self.checkBox_AngularModeToggle.setObjectName(u"checkBox_AngularModeToggle")
        self.checkBox_AngularModeToggle.setEnabled(False)
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.checkBox_AngularModeToggle.sizePolicy().hasHeightForWidth())
        self.checkBox_AngularModeToggle.setSizePolicy(sizePolicy1)
        self.checkBox_AngularModeToggle.setLayoutDirection(Qt.RightToLeft)

        self.gridLayout_12.addWidget(self.checkBox_AngularModeToggle, 6, 0, 1, 1)

        self.button_display_refl = QPushButton(self.tab_Import)
        self.button_display_refl.setObjectName(u"button_display_refl")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.button_display_refl.sizePolicy().hasHeightForWidth())
        self.button_display_refl.setSizePolicy(sizePolicy2)
        self.button_display_refl.setMinimumSize(QSize(0, 0))

        self.gridLayout_12.addWidget(self.button_display_refl, 0, 5, 1, 1)

        self.button_refl_file = QPushButton(self.tab_Import)
        self.button_refl_file.setObjectName(u"button_refl_file")
        sizePolicy2.setHeightForWidth(self.button_refl_file.sizePolicy().hasHeightForWidth())
        self.button_refl_file.setSizePolicy(sizePolicy2)
        self.button_refl_file.setMinimumSize(QSize(0, 0))
        font5 = QFont()
        font5.setPointSize(11)
        self.button_refl_file.setFont(font5)

        self.gridLayout_12.addWidget(self.button_refl_file, 0, 4, 1, 1)

        self.checkBox_ignore_hvCheck = QCheckBox(self.tab_Import)
        self.checkBox_ignore_hvCheck.setObjectName(u"checkBox_ignore_hvCheck")

        self.gridLayout_12.addWidget(self.checkBox_ignore_hvCheck, 3, 3, 1, 3)

        self.button_import = QPushButton(self.tab_Import)
        self.button_import.setObjectName(u"button_import")
        self.button_import.setEnabled(False)
        sizePolicy2.setHeightForWidth(self.button_import.sizePolicy().hasHeightForWidth())
        self.button_import.setSizePolicy(sizePolicy2)
        self.button_import.setMinimumSize(QSize(0, 0))
        self.button_import.setFont(font4)

        self.gridLayout_12.addWidget(self.button_import, 2, 3, 1, 3)

        self.button_display_ey = QPushButton(self.tab_Import)
        self.button_display_ey.setObjectName(u"button_display_ey")
        sizePolicy2.setHeightForWidth(self.button_display_ey.sizePolicy().hasHeightForWidth())
        self.button_display_ey.setSizePolicy(sizePolicy2)
        self.button_display_ey.setMinimumSize(QSize(0, 0))
        self.button_display_ey.setMaximumSize(QSize(16777215, 16777215))

        self.gridLayout_12.addWidget(self.button_display_ey, 1, 5, 1, 1)

        self.line = QFrame(self.tab_Import)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_12.addWidget(self.line, 4, 0, 1, 6)

        self.button_ey_file = QPushButton(self.tab_Import)
        self.button_ey_file.setObjectName(u"button_ey_file")
        sizePolicy2.setHeightForWidth(self.button_ey_file.sizePolicy().hasHeightForWidth())
        self.button_ey_file.setSizePolicy(sizePolicy2)
        self.button_ey_file.setMinimumSize(QSize(0, 0))
        self.button_ey_file.setFont(font5)

        self.gridLayout_12.addWidget(self.button_ey_file, 1, 4, 1, 1)

        self.display_window = QTextEdit(self.tab_Import)
        self.display_window.setObjectName(u"display_window")
        self.display_window.setLineWrapMode(QTextEdit.NoWrap)
        self.display_window.setReadOnly(True)

        self.gridLayout_12.addWidget(self.display_window, 9, 0, 1, 6)

        self.label_32 = QLabel(self.tab_Import)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_12.addWidget(self.label_32, 0, 0, 1, 1)

        self.label_41 = QLabel(self.tab_Import)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_12.addWidget(self.label_41, 1, 0, 1, 1)

        self.label_17 = QLabel(self.tab_Import)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setLayoutDirection(Qt.LeftToRight)
        self.label_17.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_12.addWidget(self.label_17, 3, 0, 1, 1)

        self.label_signal = QLabel(self.tab_Import)
        self.label_signal.setObjectName(u"label_signal")
        self.label_signal.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_12.addWidget(self.label_signal, 2, 0, 1, 1)

        self.refl_name = QLineEdit(self.tab_Import)
        self.refl_name.setObjectName(u"refl_name")
        self.refl_name.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.refl_name.sizePolicy().hasHeightForWidth())
        self.refl_name.setSizePolicy(sizePolicy1)
        self.refl_name.setMinimumSize(QSize(0, 0))
        self.refl_name.setReadOnly(True)

        self.gridLayout_12.addWidget(self.refl_name, 0, 1, 1, 3)

        self.ey_name = QLineEdit(self.tab_Import)
        self.ey_name.setObjectName(u"ey_name")
        self.ey_name.setEnabled(True)
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.ey_name.sizePolicy().hasHeightForWidth())
        self.ey_name.setSizePolicy(sizePolicy3)
        self.ey_name.setMinimumSize(QSize(0, 0))
        self.ey_name.setReadOnly(True)

        self.gridLayout_12.addWidget(self.ey_name, 1, 1, 1, 3)

        self.signal_name = QLineEdit(self.tab_Import)
        self.signal_name.setObjectName(u"signal_name")
        self.signal_name.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.signal_name.sizePolicy().hasHeightForWidth())
        self.signal_name.setSizePolicy(sizePolicy1)
        self.signal_name.setMinimumSize(QSize(0, 0))
        self.signal_name.setEchoMode(QLineEdit.Normal)

        self.gridLayout_12.addWidget(self.signal_name, 2, 1, 1, 2)

        self.column_name_label = QLabel(self.tab_Import)
        self.column_name_label.setObjectName(u"column_name_label")

        self.gridLayout_12.addWidget(self.column_name_label, 3, 1, 1, 2)

        self.button_angles_file = QPushButton(self.tab_Import)
        self.button_angles_file.setObjectName(u"button_angles_file")
        self.button_angles_file.setEnabled(False)

        self.gridLayout_12.addWidget(self.button_angles_file, 8, 4, 1, 1)

        self.button_display_angles = QPushButton(self.tab_Import)
        self.button_display_angles.setObjectName(u"button_display_angles")
        self.button_display_angles.setEnabled(False)

        self.gridLayout_12.addWidget(self.button_display_angles, 8, 5, 1, 1)

        self.lineEdit_angles_path = QLineEdit(self.tab_Import)
        self.lineEdit_angles_path.setObjectName(u"lineEdit_angles_path")
        self.lineEdit_angles_path.setEnabled(False)

        self.gridLayout_12.addWidget(self.lineEdit_angles_path, 8, 1, 1, 3)

        self.label_angles = QLabel(self.tab_Import)
        self.label_angles.setObjectName(u"label_angles")
        self.label_angles.setEnabled(False)
        self.label_angles.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_12.addWidget(self.label_angles, 8, 0, 1, 1)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_2)

        self.label_select_slice = QLabel(self.tab_Import)
        self.label_select_slice.setObjectName(u"label_select_slice")
        self.label_select_slice.setEnabled(False)

        self.horizontalLayout_7.addWidget(self.label_select_slice)

        self.spinBox_SelectedSlice = QSpinBox(self.tab_Import)
        self.spinBox_SelectedSlice.setObjectName(u"spinBox_SelectedSlice")
        self.spinBox_SelectedSlice.setEnabled(False)
        self.spinBox_SelectedSlice.setMinimum(0)
        self.spinBox_SelectedSlice.setMaximum(999)
        self.spinBox_SelectedSlice.setValue(0)

        self.horizontalLayout_7.addWidget(self.spinBox_SelectedSlice)

        self.label_sliceAngle = QLabel(self.tab_Import)
        self.label_sliceAngle.setObjectName(u"label_sliceAngle")
        self.label_sliceAngle.setEnabled(False)

        self.horizontalLayout_7.addWidget(self.label_sliceAngle)

        self.label_AngleOfSlice = QLabel(self.tab_Import)
        self.label_AngleOfSlice.setObjectName(u"label_AngleOfSlice")
        self.label_AngleOfSlice.setEnabled(False)

        self.horizontalLayout_7.addWidget(self.label_AngleOfSlice)


        self.gridLayout_12.addLayout(self.horizontalLayout_7, 6, 3, 1, 3)

        self.label_angles_file_info = QLabel(self.tab_Import)
        self.label_angles_file_info.setObjectName(u"label_angles_file_info")

        self.gridLayout_12.addWidget(self.label_angles_file_info, 6, 1, 1, 2)


        self.horizontalLayout_2.addLayout(self.gridLayout_12)

        self.verticalLayout_127 = QVBoxLayout()
        self.verticalLayout_127.setObjectName(u"verticalLayout_127")
        self.horizontalLayout_raw_refl = QHBoxLayout()
        self.horizontalLayout_raw_refl.setObjectName(u"horizontalLayout_raw_refl")

        self.verticalLayout_127.addLayout(self.horizontalLayout_raw_refl)

        self.horizontalLayout_raw_ey = QHBoxLayout()
        self.horizontalLayout_raw_ey.setObjectName(u"horizontalLayout_raw_ey")

        self.verticalLayout_127.addLayout(self.horizontalLayout_raw_ey)


        self.horizontalLayout_2.addLayout(self.verticalLayout_127)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(1, 1)
        self.tab_Main.addTab(self.tab_Import, "")
        self.tab_Fit_Refl = QWidget()
        self.tab_Fit_Refl.setObjectName(u"tab_Fit_Refl")
        self.horizontalLayout_10 = QHBoxLayout(self.tab_Fit_Refl)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_Norm_fit = QLabel(self.tab_Fit_Refl)
        self.label_Norm_fit.setObjectName(u"label_Norm_fit")
        palette = QPalette()
        brush = QBrush(QColor(255, 0, 0, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        brush1 = QBrush(QColor(159, 158, 158, 255))
        brush1.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_Norm_fit.setPalette(palette)
        self.label_Norm_fit.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_2.addWidget(self.label_Norm_fit, 2, 0, 1, 1)

        self.label_pm_1 = QLabel(self.tab_Fit_Refl)
        self.label_pm_1.setObjectName(u"label_pm_1")
        palette1 = QPalette()
        brush2 = QBrush(QColor(0, 0, 255, 255))
        brush2.setStyle(Qt.BrushStyle.SolidPattern)
        palette1.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette1.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette1.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_1.setPalette(palette1)
        self.label_pm_1.setAlignment(Qt.AlignCenter)

        self.gridLayout_2.addWidget(self.label_pm_1, 1, 4, 1, 1)

        self.label_pm_2 = QLabel(self.tab_Fit_Refl)
        self.label_pm_2.setObjectName(u"label_pm_2")
        palette2 = QPalette()
        palette2.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette2.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette2.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_2.setPalette(palette2)
        self.label_pm_2.setAlignment(Qt.AlignCenter)

        self.gridLayout_2.addWidget(self.label_pm_2, 2, 4, 1, 1)

        self.label_DR_fit = QLabel(self.tab_Fit_Refl)
        self.label_DR_fit.setObjectName(u"label_DR_fit")
        palette3 = QPalette()
        palette3.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        palette3.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        palette3.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_DR_fit.setPalette(palette3)
        self.label_DR_fit.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_2.addWidget(self.label_DR_fit, 3, 0, 1, 1)

        self.label_pm_3 = QLabel(self.tab_Fit_Refl)
        self.label_pm_3.setObjectName(u"label_pm_3")
        palette4 = QPalette()
        palette4.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette4.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette4.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_3.setPalette(palette4)
        self.label_pm_3.setAlignment(Qt.AlignCenter)

        self.gridLayout_2.addWidget(self.label_pm_3, 3, 4, 1, 1)

        self.label_DE_fit = QLabel(self.tab_Fit_Refl)
        self.label_DE_fit.setObjectName(u"label_DE_fit")
        palette5 = QPalette()
        palette5.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        palette5.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        palette5.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_DE_fit.setPalette(palette5)
        self.label_DE_fit.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_2.addWidget(self.label_DE_fit, 4, 0, 1, 1)

        self.label_pm_4 = QLabel(self.tab_Fit_Refl)
        self.label_pm_4.setObjectName(u"label_pm_4")
        palette6 = QPalette()
        palette6.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette6.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette6.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_4.setPalette(palette6)
        self.label_pm_4.setAlignment(Qt.AlignCenter)

        self.gridLayout_2.addWidget(self.label_pm_4, 4, 4, 1, 1)

        self.doubleSpinBox_ReflFit_sigma = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_sigma.setObjectName(u"doubleSpinBox_ReflFit_sigma")
        palette7 = QPalette()
        palette7.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette7.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette7.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_sigma.setPalette(palette7)
        self.doubleSpinBox_ReflFit_sigma.setFrame(False)
        self.doubleSpinBox_ReflFit_sigma.setReadOnly(True)
        self.doubleSpinBox_ReflFit_sigma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_sigma.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_sigma.setDecimals(5)
        self.doubleSpinBox_ReflFit_sigma.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflFit_sigma.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflFit_sigma.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_sigma, 1, 3, 1, 1)

        self.doubleSpinBox_ReflFit_N = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_N.setObjectName(u"doubleSpinBox_ReflFit_N")
        palette8 = QPalette()
        palette8.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette8.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette8.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_N.setPalette(palette8)
        self.doubleSpinBox_ReflFit_N.setFrame(False)
        self.doubleSpinBox_ReflFit_N.setReadOnly(True)
        self.doubleSpinBox_ReflFit_N.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_N.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_N.setDecimals(5)
        self.doubleSpinBox_ReflFit_N.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflFit_N.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflFit_N.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_N, 2, 3, 1, 1)

        self.doubleSpinBox_ReflFit_dr = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_dr.setObjectName(u"doubleSpinBox_ReflFit_dr")
        palette9 = QPalette()
        palette9.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette9.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette9.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_dr.setPalette(palette9)
        self.doubleSpinBox_ReflFit_dr.setFrame(False)
        self.doubleSpinBox_ReflFit_dr.setReadOnly(True)
        self.doubleSpinBox_ReflFit_dr.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_dr.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_dr.setDecimals(5)
        self.doubleSpinBox_ReflFit_dr.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflFit_dr.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflFit_dr.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_dr, 3, 3, 1, 1)

        self.doubleSpinBox_ReflFit_de = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_de.setObjectName(u"doubleSpinBox_ReflFit_de")
        palette10 = QPalette()
        palette10.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette10.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette10.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_de.setPalette(palette10)
        self.doubleSpinBox_ReflFit_de.setFrame(False)
        self.doubleSpinBox_ReflFit_de.setReadOnly(True)
        self.doubleSpinBox_ReflFit_de.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_de.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_de.setDecimals(5)
        self.doubleSpinBox_ReflFit_de.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflFit_de.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflFit_de.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_de, 4, 3, 1, 1)

        self.doubleSpinBox_ReflDeviation_sigma = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflDeviation_sigma.setObjectName(u"doubleSpinBox_ReflDeviation_sigma")
        palette11 = QPalette()
        palette11.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette11.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette11.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflDeviation_sigma.setPalette(palette11)
        self.doubleSpinBox_ReflDeviation_sigma.setFrame(False)
        self.doubleSpinBox_ReflDeviation_sigma.setReadOnly(True)
        self.doubleSpinBox_ReflDeviation_sigma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflDeviation_sigma.setKeyboardTracking(False)
        self.doubleSpinBox_ReflDeviation_sigma.setDecimals(5)
        self.doubleSpinBox_ReflDeviation_sigma.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_sigma.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_sigma.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflDeviation_sigma, 1, 5, 1, 1)

        self.doubleSpinBox_ReflDeviation_N = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflDeviation_N.setObjectName(u"doubleSpinBox_ReflDeviation_N")
        palette12 = QPalette()
        palette12.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette12.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette12.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflDeviation_N.setPalette(palette12)
        self.doubleSpinBox_ReflDeviation_N.setFrame(False)
        self.doubleSpinBox_ReflDeviation_N.setReadOnly(True)
        self.doubleSpinBox_ReflDeviation_N.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflDeviation_N.setKeyboardTracking(False)
        self.doubleSpinBox_ReflDeviation_N.setDecimals(5)
        self.doubleSpinBox_ReflDeviation_N.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_N.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_N.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflDeviation_N, 2, 5, 1, 1)

        self.doubleSpinBox_ReflDeviation_dr = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflDeviation_dr.setObjectName(u"doubleSpinBox_ReflDeviation_dr")
        palette13 = QPalette()
        palette13.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette13.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette13.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflDeviation_dr.setPalette(palette13)
        self.doubleSpinBox_ReflDeviation_dr.setFrame(False)
        self.doubleSpinBox_ReflDeviation_dr.setReadOnly(True)
        self.doubleSpinBox_ReflDeviation_dr.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflDeviation_dr.setKeyboardTracking(False)
        self.doubleSpinBox_ReflDeviation_dr.setDecimals(5)
        self.doubleSpinBox_ReflDeviation_dr.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_dr.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_dr.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflDeviation_dr, 3, 5, 1, 1)

        self.doubleSpinBox_ReflDeviation_de = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflDeviation_de.setObjectName(u"doubleSpinBox_ReflDeviation_de")
        palette14 = QPalette()
        palette14.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette14.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette14.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflDeviation_de.setPalette(palette14)
        self.doubleSpinBox_ReflDeviation_de.setFrame(False)
        self.doubleSpinBox_ReflDeviation_de.setReadOnly(True)
        self.doubleSpinBox_ReflDeviation_de.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflDeviation_de.setKeyboardTracking(False)
        self.doubleSpinBox_ReflDeviation_de.setDecimals(5)
        self.doubleSpinBox_ReflDeviation_de.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_de.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflDeviation_de.setSingleStep(0.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflDeviation_de, 4, 5, 1, 1)

        self.label_5 = QLabel(self.tab_Fit_Refl)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.gridLayout_2.addWidget(self.label_5, 0, 2, 1, 1)

        self.QTextEdit_FitResult_Refl = QTextEdit(self.tab_Fit_Refl)
        self.QTextEdit_FitResult_Refl.setObjectName(u"QTextEdit_FitResult_Refl")
        self.QTextEdit_FitResult_Refl.setLineWrapMode(QTextEdit.NoWrap)
        self.QTextEdit_FitResult_Refl.setReadOnly(True)

        self.gridLayout_2.addWidget(self.QTextEdit_FitResult_Refl, 7, 0, 1, 6)

        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.horizontalSpacer_10 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_32.addItem(self.horizontalSpacer_10)

        self.label_refl_chi = QLabel(self.tab_Fit_Refl)
        self.label_refl_chi.setObjectName(u"label_refl_chi")
        self.label_refl_chi.setEnabled(True)
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy4.setHorizontalStretch(20)
        sizePolicy4.setVerticalStretch(40)
        sizePolicy4.setHeightForWidth(self.label_refl_chi.sizePolicy().hasHeightForWidth())
        self.label_refl_chi.setSizePolicy(sizePolicy4)
        self.label_refl_chi.setMinimumSize(QSize(0, 0))
        font6 = QFont()
        font6.setPointSize(20)
        self.label_refl_chi.setFont(font6)
        self.label_refl_chi.setTextFormat(Qt.AutoText)
        self.label_refl_chi.setScaledContents(False)
        self.label_refl_chi.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_32.addWidget(self.label_refl_chi)

        self.label_2 = QLabel(self.tab_Fit_Refl)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setEnabled(True)
        font7 = QFont()
        font7.setPointSize(14)
        self.label_2.setFont(font7)
        self.label_2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_32.addWidget(self.label_2)

        self.doubleSpinBox_ReflFit_RedChiSquare = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_RedChiSquare.setObjectName(u"doubleSpinBox_ReflFit_RedChiSquare")
        self.doubleSpinBox_ReflFit_RedChiSquare.setEnabled(True)
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.doubleSpinBox_ReflFit_RedChiSquare.sizePolicy().hasHeightForWidth())
        self.doubleSpinBox_ReflFit_RedChiSquare.setSizePolicy(sizePolicy5)
        palette15 = QPalette()
        palette15.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette15.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette15.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_RedChiSquare.setPalette(palette15)
        font8 = QFont()
        font8.setPointSize(12)
        font8.setBold(True)
        self.doubleSpinBox_ReflFit_RedChiSquare.setFont(font8)
        self.doubleSpinBox_ReflFit_RedChiSquare.setFrame(False)
        self.doubleSpinBox_ReflFit_RedChiSquare.setReadOnly(True)
        self.doubleSpinBox_ReflFit_RedChiSquare.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_RedChiSquare.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_RedChiSquare.setDecimals(5)
        self.doubleSpinBox_ReflFit_RedChiSquare.setMinimum(-999.000000000000000)
        self.doubleSpinBox_ReflFit_RedChiSquare.setMaximum(9999.000000000000000)
        self.doubleSpinBox_ReflFit_RedChiSquare.setSingleStep(0.000000000000000)

        self.horizontalLayout_32.addWidget(self.doubleSpinBox_ReflFit_RedChiSquare)

        self.horizontalSpacer_11 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_32.addItem(self.horizontalSpacer_11)

        self.label_refl_RSquared = QLabel(self.tab_Fit_Refl)
        self.label_refl_RSquared.setObjectName(u"label_refl_RSquared")
        font9 = QFont()
        font9.setFamilies([u"Symbola"])
        font9.setPointSize(14)
        font9.setBold(False)
        font9.setItalic(False)
        self.label_refl_RSquared.setFont(font9)
        self.label_refl_RSquared.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_32.addWidget(self.label_refl_RSquared)

        self.label_22 = QLabel(self.tab_Fit_Refl)
        self.label_22.setObjectName(u"label_22")
        font10 = QFont()
        font10.setFamilies([u"Ubuntu"])
        font10.setPointSize(14)
        self.label_22.setFont(font10)
        self.label_22.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_32.addWidget(self.label_22)

        self.doubleSpinBox_ReflFit_RSquared = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_RSquared.setObjectName(u"doubleSpinBox_ReflFit_RSquared")
        palette16 = QPalette()
        palette16.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette16.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette16.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_RSquared.setPalette(palette16)
        self.doubleSpinBox_ReflFit_RSquared.setFont(font8)
        self.doubleSpinBox_ReflFit_RSquared.setFrame(False)
        self.doubleSpinBox_ReflFit_RSquared.setReadOnly(True)
        self.doubleSpinBox_ReflFit_RSquared.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_RSquared.setDecimals(5)
        self.doubleSpinBox_ReflFit_RSquared.setMinimum(-1.000000000000000)
        self.doubleSpinBox_ReflFit_RSquared.setMaximum(1.000000000000000)

        self.horizontalLayout_32.addWidget(self.doubleSpinBox_ReflFit_RSquared)


        self.gridLayout_2.addLayout(self.horizontalLayout_32, 6, 0, 1, 6)

        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_sigma_fit = QLabel(self.tab_Fit_Refl)
        self.label_sigma_fit.setObjectName(u"label_sigma_fit")
        self.label_sigma_fit.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_24.addWidget(self.label_sigma_fit)

        self.doubleSpinBox_ReflFit_InitVal_Sigma = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setObjectName(u"doubleSpinBox_ReflFit_InitVal_Sigma")
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setDecimals(3)
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setMaximum(10.000000000000000)
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setSingleStep(0.100000000000000)
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setValue(0.100000000000000)

        self.horizontalLayout_24.addWidget(self.doubleSpinBox_ReflFit_InitVal_Sigma)


        self.gridLayout_2.addLayout(self.horizontalLayout_24, 1, 2, 1, 1)

        self.button_set_refl = QPushButton(self.tab_Fit_Refl)
        self.button_set_refl.setObjectName(u"button_set_refl")
        self.button_set_refl.setEnabled(False)

        self.gridLayout_2.addWidget(self.button_set_refl, 0, 0, 1, 2)

        self.doubleSpinBox_ReflFit_InitVal_Norm = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setObjectName(u"doubleSpinBox_ReflFit_InitVal_Norm")
        palette17 = QPalette()
        palette17.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette17.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette17.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setPalette(palette17)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setDecimals(3)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflFit_InitVal_Norm.setSingleStep(100.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_InitVal_Norm, 2, 1, 1, 2)

        self.doubleSpinBox_ReflFit_InitVal_Bgd = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setObjectName(u"doubleSpinBox_ReflFit_InitVal_Bgd")
        palette18 = QPalette()
        palette18.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette18.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette18.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setPalette(palette18)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setDecimals(3)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setMinimum(-999999.000000000000000)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ReflFit_InitVal_Bgd.setSingleStep(10.000000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_InitVal_Bgd, 3, 1, 1, 2)

        self.doubleSpinBox_ReflFit_InitVal_DeltaE = QDoubleSpinBox(self.tab_Fit_Refl)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setObjectName(u"doubleSpinBox_ReflFit_InitVal_DeltaE")
        palette19 = QPalette()
        palette19.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette19.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette19.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setPalette(palette19)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setKeyboardTracking(False)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setDecimals(3)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setMinimum(-999.000000000000000)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setMaximum(999.000000000000000)
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setSingleStep(0.100000000000000)

        self.gridLayout_2.addWidget(self.doubleSpinBox_ReflFit_InitVal_DeltaE, 4, 1, 1, 2)

        self.label_estimate_3 = QLabel(self.tab_Fit_Refl)
        self.label_estimate_3.setObjectName(u"label_estimate_3")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(30)
        sizePolicy6.setHeightForWidth(self.label_estimate_3.sizePolicy().hasHeightForWidth())
        self.label_estimate_3.setSizePolicy(sizePolicy6)
        palette20 = QPalette()
        palette20.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette20.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette20.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_estimate_3.setPalette(palette20)
        self.label_estimate_3.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.gridLayout_2.addWidget(self.label_estimate_3, 0, 3, 1, 3)

        self.button_fit_refl = QPushButton(self.tab_Fit_Refl)
        self.button_fit_refl.setObjectName(u"button_fit_refl")
        self.button_fit_refl.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.button_fit_refl.sizePolicy().hasHeightForWidth())
        self.button_fit_refl.setSizePolicy(sizePolicy1)
        self.button_fit_refl.setMinimumSize(QSize(0, 0))
        self.button_fit_refl.setMaximumSize(QSize(16777215, 16777215))
        self.button_fit_refl.setFont(font4)

        self.gridLayout_2.addWidget(self.button_fit_refl, 5, 3, 1, 3)

        self.label_54 = QLabel(self.tab_Fit_Refl)
        self.label_54.setObjectName(u"label_54")
        palette21 = QPalette()
        palette21.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        palette21.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        palette21.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_54.setPalette(palette21)

        self.gridLayout_2.addWidget(self.label_54, 1, 0, 1, 2)


        self.horizontalLayout_10.addLayout(self.gridLayout_2)

        self.verticalLayout_fit_refl = QVBoxLayout()
        self.verticalLayout_fit_refl.setObjectName(u"verticalLayout_fit_refl")

        self.horizontalLayout_10.addLayout(self.verticalLayout_fit_refl)

        self.horizontalLayout_10.setStretch(1, 1)
        self.tab_Main.addTab(self.tab_Fit_Refl, "")
        self.tab_Fit_EY = QWidget()
        self.tab_Fit_EY.setObjectName(u"tab_Fit_EY")
        self.verticalLayout_2 = QVBoxLayout(self.tab_Fit_EY)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.line_9 = QFrame(self.tab_Fit_EY)
        self.line_9.setObjectName(u"line_9")
        self.line_9.setFrameShape(QFrame.Shape.VLine)
        self.line_9.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout_26.addWidget(self.line_9)

        self.horizontalSpacer_17 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_26.addItem(self.horizontalSpacer_17)

        self.label_pol = QLabel(self.tab_Fit_EY)
        self.label_pol.setObjectName(u"label_pol")

        self.horizontalLayout_26.addWidget(self.label_pol)

        self.horizontalSpacer_16 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_26.addItem(self.horizontalSpacer_16)

        self.label_theta_p_2 = QLabel(self.tab_Fit_EY)
        self.label_theta_p_2.setObjectName(u"label_theta_p_2")
        self.label_theta_p_2.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_26.addWidget(self.label_theta_p_2)

        self.doubleSpinBox_ndp_phi = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_ndp_phi.setObjectName(u"doubleSpinBox_ndp_phi")
        self.doubleSpinBox_ndp_phi.setFrame(True)
        self.doubleSpinBox_ndp_phi.setReadOnly(False)
        self.doubleSpinBox_ndp_phi.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ndp_phi.setKeyboardTracking(False)
        self.doubleSpinBox_ndp_phi.setDecimals(3)
        self.doubleSpinBox_ndp_phi.setMinimum(-180.000000000000000)
        self.doubleSpinBox_ndp_phi.setMaximum(180.000000000000000)
        self.doubleSpinBox_ndp_phi.setSingleStep(1.000000000000000)
        self.doubleSpinBox_ndp_phi.setValue(90.000000000000000)

        self.horizontalLayout_26.addWidget(self.doubleSpinBox_ndp_phi)

        self.label_4 = QLabel(self.tab_Fit_EY)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_26.addWidget(self.label_4)

        self.doubleSpinBox_EYinit_Pe = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_Pe.setObjectName(u"doubleSpinBox_EYinit_Pe")
        palette22 = QPalette()
        palette22.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette22.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette22.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_Pe.setPalette(palette22)
        self.doubleSpinBox_EYinit_Pe.setFrame(False)
        self.doubleSpinBox_EYinit_Pe.setReadOnly(True)
        self.doubleSpinBox_EYinit_Pe.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_Pe.setDecimals(5)
        self.doubleSpinBox_EYinit_Pe.setMinimum(-999.000000000000000)
        self.doubleSpinBox_EYinit_Pe.setMaximum(999.000000000000000)
        self.doubleSpinBox_EYinit_Pe.setValue(0.000000000000000)

        self.horizontalLayout_26.addWidget(self.doubleSpinBox_EYinit_Pe)


        self.gridLayout_3.addLayout(self.horizontalLayout_26, 3, 2, 1, 4)

        self.horizontalLayout_29 = QHBoxLayout()
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalSpacer_19 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_29.addItem(self.horizontalSpacer_19)

        self.checkBox_ignore_MonteCarlo = QCheckBox(self.tab_Fit_EY)
        self.checkBox_ignore_MonteCarlo.setObjectName(u"checkBox_ignore_MonteCarlo")

        self.horizontalLayout_29.addWidget(self.checkBox_ignore_MonteCarlo)


        self.gridLayout_3.addLayout(self.horizontalLayout_29, 13, 1, 1, 2)

        self.doubleSpinBox_stddev_gamma = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_stddev_gamma.setObjectName(u"doubleSpinBox_stddev_gamma")
        self.doubleSpinBox_stddev_gamma.setEnabled(True)
        palette23 = QPalette()
        palette23.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette23.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette23.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_stddev_gamma.setPalette(palette23)
        self.doubleSpinBox_stddev_gamma.setFrame(False)
        self.doubleSpinBox_stddev_gamma.setReadOnly(True)
        self.doubleSpinBox_stddev_gamma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_stddev_gamma.setDecimals(5)
        self.doubleSpinBox_stddev_gamma.setMinimum(-999.000000000000000)
        self.doubleSpinBox_stddev_gamma.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_stddev_gamma, 9, 5, 1, 1)

        self.doubleSpinBox_fc = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_fc.setObjectName(u"doubleSpinBox_fc")
        palette24 = QPalette()
        palette24.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette24.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette24.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_fc.setPalette(palette24)
        self.doubleSpinBox_fc.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_fc.setKeyboardTracking(True)
        self.doubleSpinBox_fc.setDecimals(5)
        self.doubleSpinBox_fc.setMinimum(-1.000000000000000)
        self.doubleSpinBox_fc.setMaximum(2.000000000000000)
        self.doubleSpinBox_fc.setSingleStep(0.010000000000000)
        self.doubleSpinBox_fc.setValue(0.500000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_fc, 6, 1, 1, 1)

        self.horizontalSlider_manual_fc = QSlider(self.tab_Fit_EY)
        self.horizontalSlider_manual_fc.setObjectName(u"horizontalSlider_manual_fc")
        self.horizontalSlider_manual_fc.setEnabled(True)
        self.horizontalSlider_manual_fc.setMinimum(-1000)
        self.horizontalSlider_manual_fc.setMaximum(2000)
        self.horizontalSlider_manual_fc.setSingleStep(10)
        self.horizontalSlider_manual_fc.setPageStep(100)
        self.horizontalSlider_manual_fc.setValue(500)
        self.horizontalSlider_manual_fc.setTracking(True)
        self.horizontalSlider_manual_fc.setOrientation(Qt.Horizontal)

        self.gridLayout_3.addWidget(self.horizontalSlider_manual_fc, 6, 2, 1, 1)

        self.label_pm_7 = QLabel(self.tab_Fit_EY)
        self.label_pm_7.setObjectName(u"label_pm_7")
        palette25 = QPalette()
        palette25.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette25.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette25.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_7.setPalette(palette25)
        self.label_pm_7.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_pm_7, 6, 4, 1, 1)

        self.label_estimate_2 = QLabel(self.tab_Fit_EY)
        self.label_estimate_2.setObjectName(u"label_estimate_2")
        sizePolicy6.setHeightForWidth(self.label_estimate_2.sizePolicy().hasHeightForWidth())
        self.label_estimate_2.setSizePolicy(sizePolicy6)
        palette26 = QPalette()
        palette26.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette26.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette26.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_estimate_2.setPalette(palette26)
        self.label_estimate_2.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.gridLayout_3.addWidget(self.label_estimate_2, 5, 3, 1, 3)

        self.horizontalLayout_30 = QHBoxLayout()
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.checkBox_eyfit_fitgamma = QCheckBox(self.tab_Fit_EY)
        self.checkBox_eyfit_fitgamma.setObjectName(u"checkBox_eyfit_fitgamma")
        self.checkBox_eyfit_fitgamma.setLayoutDirection(Qt.LeftToRight)

        self.horizontalLayout_30.addWidget(self.checkBox_eyfit_fitgamma)

        self.label_gamma = QLabel(self.tab_Fit_EY)
        self.label_gamma.setObjectName(u"label_gamma")

        self.horizontalLayout_30.addWidget(self.label_gamma)

        self.horizontalLayout_30.setStretch(1, 10)

        self.gridLayout_3.addLayout(self.horizontalLayout_30, 9, 0, 1, 1)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.checkBox_eyfit_fitN = QCheckBox(self.tab_Fit_EY)
        self.checkBox_eyfit_fitN.setObjectName(u"checkBox_eyfit_fitN")
        self.checkBox_eyfit_fitN.setChecked(True)

        self.horizontalLayout_11.addWidget(self.checkBox_eyfit_fitN)

        self.label_37 = QLabel(self.tab_Fit_EY)
        self.label_37.setObjectName(u"label_37")

        self.horizontalLayout_11.addWidget(self.label_37)

        self.horizontalLayout_11.setStretch(1, 1)

        self.gridLayout_3.addLayout(self.horizontalLayout_11, 8, 0, 1, 1)

        self.pushButton_reset_initial_parameters = QPushButton(self.tab_Fit_EY)
        self.pushButton_reset_initial_parameters.setObjectName(u"pushButton_reset_initial_parameters")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.pushButton_reset_initial_parameters.sizePolicy().hasHeightForWidth())
        self.pushButton_reset_initial_parameters.setSizePolicy(sizePolicy7)

        self.gridLayout_3.addWidget(self.pushButton_reset_initial_parameters, 5, 0, 1, 1)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_12)

        self.label_ey_RSquared = QLabel(self.tab_Fit_EY)
        self.label_ey_RSquared.setObjectName(u"label_ey_RSquared")
        font11 = QFont()
        font11.setFamilies([u"Symbola"])
        font11.setPointSize(14)
        self.label_ey_RSquared.setFont(font11)
        self.label_ey_RSquared.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_6.addWidget(self.label_ey_RSquared)

        self.label_15 = QLabel(self.tab_Fit_EY)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setFont(font10)
        self.label_15.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_6.addWidget(self.label_15)

        self.doubleSpinBox_eyFit_RSquared = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_eyFit_RSquared.setObjectName(u"doubleSpinBox_eyFit_RSquared")
        palette27 = QPalette()
        palette27.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette27.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette27.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_eyFit_RSquared.setPalette(palette27)
        self.doubleSpinBox_eyFit_RSquared.setFont(font8)
        self.doubleSpinBox_eyFit_RSquared.setFrame(False)
        self.doubleSpinBox_eyFit_RSquared.setReadOnly(True)
        self.doubleSpinBox_eyFit_RSquared.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_eyFit_RSquared.setKeyboardTracking(False)
        self.doubleSpinBox_eyFit_RSquared.setDecimals(5)
        self.doubleSpinBox_eyFit_RSquared.setMinimum(-1.000000000000000)
        self.doubleSpinBox_eyFit_RSquared.setMaximum(1.000000000000000)

        self.horizontalLayout_6.addWidget(self.doubleSpinBox_eyFit_RSquared)

        self.label_fit_ey_chi = QLabel(self.tab_Fit_EY)
        self.label_fit_ey_chi.setObjectName(u"label_fit_ey_chi")
        sizePolicy6.setHeightForWidth(self.label_fit_ey_chi.sizePolicy().hasHeightForWidth())
        self.label_fit_ey_chi.setSizePolicy(sizePolicy6)
        self.label_fit_ey_chi.setFont(font6)
        self.label_fit_ey_chi.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_6.addWidget(self.label_fit_ey_chi)

        self.label_16 = QLabel(self.tab_Fit_EY)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font7)
        self.label_16.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_6.addWidget(self.label_16)

        self.doubleSpinBox_FitEY_RedChiSquare = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_FitEY_RedChiSquare.setObjectName(u"doubleSpinBox_FitEY_RedChiSquare")
        sizePolicy5.setHeightForWidth(self.doubleSpinBox_FitEY_RedChiSquare.sizePolicy().hasHeightForWidth())
        self.doubleSpinBox_FitEY_RedChiSquare.setSizePolicy(sizePolicy5)
        palette28 = QPalette()
        palette28.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette28.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette28.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_FitEY_RedChiSquare.setPalette(palette28)
        self.doubleSpinBox_FitEY_RedChiSquare.setFont(font8)
        self.doubleSpinBox_FitEY_RedChiSquare.setFrame(False)
        self.doubleSpinBox_FitEY_RedChiSquare.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.doubleSpinBox_FitEY_RedChiSquare.setReadOnly(True)
        self.doubleSpinBox_FitEY_RedChiSquare.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_FitEY_RedChiSquare.setKeyboardTracking(False)
        self.doubleSpinBox_FitEY_RedChiSquare.setDecimals(5)
        self.doubleSpinBox_FitEY_RedChiSquare.setMinimum(0.000000000000000)
        self.doubleSpinBox_FitEY_RedChiSquare.setMaximum(9999.000000000000000)

        self.horizontalLayout_6.addWidget(self.doubleSpinBox_FitEY_RedChiSquare)


        self.gridLayout_3.addLayout(self.horizontalLayout_6, 14, 3, 1, 3)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.checkBox_display_manual_EY = QCheckBox(self.tab_Fit_EY)
        self.checkBox_display_manual_EY.setObjectName(u"checkBox_display_manual_EY")
        palette29 = QPalette()
        palette29.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        palette29.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette29.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.ButtonText, brush)
        palette29.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        palette29.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette29.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.ButtonText, brush)
        palette29.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        palette29.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        palette29.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ButtonText, brush1)
        self.checkBox_display_manual_EY.setPalette(palette29)
        self.checkBox_display_manual_EY.setChecked(False)

        self.horizontalLayout_3.addWidget(self.checkBox_display_manual_EY)

        self.label_initialChiSquared = QLabel(self.tab_Fit_EY)
        self.label_initialChiSquared.setObjectName(u"label_initialChiSquared")
        self.label_initialChiSquared.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.label_initialChiSquared)

        self.label_9 = QLabel(self.tab_Fit_EY)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_3.addWidget(self.label_9)

        self.doubleSpinBox_manual_chisq = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_manual_chisq.setObjectName(u"doubleSpinBox_manual_chisq")
        self.doubleSpinBox_manual_chisq.setEnabled(True)
        palette30 = QPalette()
        palette30.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette30.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette30.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_manual_chisq.setPalette(palette30)
        self.doubleSpinBox_manual_chisq.setFrame(False)
        self.doubleSpinBox_manual_chisq.setReadOnly(True)
        self.doubleSpinBox_manual_chisq.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_manual_chisq.setKeyboardTracking(False)
        self.doubleSpinBox_manual_chisq.setDecimals(5)
        self.doubleSpinBox_manual_chisq.setMaximum(999999999.000000000000000)

        self.horizontalLayout_3.addWidget(self.doubleSpinBox_manual_chisq)

        self.horizontalSpacer_18 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_18)


        self.gridLayout_3.addLayout(self.horizontalLayout_3, 14, 0, 1, 3)

        self.doubleSpinBox_stddev_ey_pc = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_stddev_ey_pc.setObjectName(u"doubleSpinBox_stddev_ey_pc")
        palette31 = QPalette()
        palette31.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette31.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette31.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_stddev_ey_pc.setPalette(palette31)
        self.doubleSpinBox_stddev_ey_pc.setFrame(False)
        self.doubleSpinBox_stddev_ey_pc.setReadOnly(True)
        self.doubleSpinBox_stddev_ey_pc.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_stddev_ey_pc.setDecimals(5)
        self.doubleSpinBox_stddev_ey_pc.setMinimum(-999.000000000000000)
        self.doubleSpinBox_stddev_ey_pc.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_stddev_ey_pc, 7, 5, 1, 1)

        self.label_10 = QLabel(self.tab_Fit_EY)
        self.label_10.setObjectName(u"label_10")
        palette32 = QPalette()
        palette32.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette32.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette32.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_10.setPalette(palette32)

        self.gridLayout_3.addWidget(self.label_10, 8, 4, 1, 1)

        self.doubleSpinBox_n = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_n.setObjectName(u"doubleSpinBox_n")
        palette33 = QPalette()
        palette33.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette33.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette33.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_n.setPalette(palette33)
        self.doubleSpinBox_n.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_n.setKeyboardTracking(True)
        self.doubleSpinBox_n.setDecimals(5)
        self.doubleSpinBox_n.setMinimum(0.000000000000000)
        self.doubleSpinBox_n.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_n.setSingleStep(100.000000000000000)
        self.doubleSpinBox_n.setValue(0.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_n, 8, 1, 1, 1)

        self.label_pm_9 = QLabel(self.tab_Fit_EY)
        self.label_pm_9.setObjectName(u"label_pm_9")
        palette34 = QPalette()
        palette34.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette34.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette34.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_9.setPalette(palette34)
        self.label_pm_9.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_pm_9, 12, 4, 1, 1)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.checkBox_eyfit_fitSr = QCheckBox(self.tab_Fit_EY)
        self.checkBox_eyfit_fitSr.setObjectName(u"checkBox_eyfit_fitSr")
        self.checkBox_eyfit_fitSr.setLayoutDirection(Qt.LeftToRight)

        self.horizontalLayout_21.addWidget(self.checkBox_eyfit_fitSr)

        self.label_sr = QLabel(self.tab_Fit_EY)
        self.label_sr.setObjectName(u"label_sr")

        self.horizontalLayout_21.addWidget(self.label_sr)

        self.horizontalLayout_21.setStretch(1, 10)

        self.gridLayout_3.addLayout(self.horizontalLayout_21, 12, 0, 1, 1)

        self.doubleSpinBox_EYFit_Sr = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYFit_Sr.setObjectName(u"doubleSpinBox_EYFit_Sr")
        self.doubleSpinBox_EYFit_Sr.setEnabled(True)
        palette35 = QPalette()
        palette35.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette35.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette35.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYFit_Sr.setPalette(palette35)
        self.doubleSpinBox_EYFit_Sr.setFrame(False)
        self.doubleSpinBox_EYFit_Sr.setReadOnly(True)
        self.doubleSpinBox_EYFit_Sr.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYFit_Sr.setDecimals(5)
        self.doubleSpinBox_EYFit_Sr.setMinimum(-999.000000000000000)
        self.doubleSpinBox_EYFit_Sr.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_EYFit_Sr, 12, 3, 1, 1)

        self.doubleSpinBox_stddev_Sr = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_stddev_Sr.setObjectName(u"doubleSpinBox_stddev_Sr")
        self.doubleSpinBox_stddev_Sr.setEnabled(True)
        palette36 = QPalette()
        palette36.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette36.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette36.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_stddev_Sr.setPalette(palette36)
        self.doubleSpinBox_stddev_Sr.setFrame(False)
        self.doubleSpinBox_stddev_Sr.setReadOnly(True)
        self.doubleSpinBox_stddev_Sr.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_stddev_Sr.setDecimals(5)
        self.doubleSpinBox_stddev_Sr.setMinimum(-999.000000000000000)
        self.doubleSpinBox_stddev_Sr.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_stddev_Sr, 12, 5, 1, 1)

        self.button_fit_ey = QPushButton(self.tab_Fit_EY)
        self.button_fit_ey.setObjectName(u"button_fit_ey")
        self.button_fit_ey.setEnabled(False)
        sizePolicy8 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy8.setHorizontalStretch(0)
        sizePolicy8.setVerticalStretch(0)
        sizePolicy8.setHeightForWidth(self.button_fit_ey.sizePolicy().hasHeightForWidth())
        self.button_fit_ey.setSizePolicy(sizePolicy8)
        self.button_fit_ey.setMinimumSize(QSize(0, 0))
        self.button_fit_ey.setFont(font4)

        self.gridLayout_3.addWidget(self.button_fit_ey, 13, 3, 1, 3)

        self.label_pm_10 = QLabel(self.tab_Fit_EY)
        self.label_pm_10.setObjectName(u"label_pm_10")
        palette37 = QPalette()
        palette37.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette37.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette37.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_10.setPalette(palette37)
        self.label_pm_10.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_pm_10, 9, 4, 1, 1)

        self.doubleSpinBox_EYFit_gamma = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYFit_gamma.setObjectName(u"doubleSpinBox_EYFit_gamma")
        self.doubleSpinBox_EYFit_gamma.setEnabled(True)
        palette38 = QPalette()
        palette38.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette38.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette38.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYFit_gamma.setPalette(palette38)
        self.doubleSpinBox_EYFit_gamma.setFrame(False)
        self.doubleSpinBox_EYFit_gamma.setReadOnly(True)
        self.doubleSpinBox_EYFit_gamma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYFit_gamma.setDecimals(5)
        self.doubleSpinBox_EYFit_gamma.setMinimum(-999.000000000000000)
        self.doubleSpinBox_EYFit_gamma.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_EYFit_gamma, 9, 3, 1, 1)

        self.gridLayout_txtFiles = QGridLayout()
        self.gridLayout_txtFiles.setObjectName(u"gridLayout_txtFiles")
        self.gridLayout_txtFiles.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_35 = QLabel(self.tab_Fit_EY)
        self.label_35.setObjectName(u"label_35")

        self.horizontalLayout_13.addWidget(self.label_35)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_13.addItem(self.horizontalSpacer_8)

        self.pushButton_exportGammaFile = QPushButton(self.tab_Fit_EY)
        self.pushButton_exportGammaFile.setObjectName(u"pushButton_exportGammaFile")

        self.horizontalLayout_13.addWidget(self.pushButton_exportGammaFile)


        self.gridLayout_txtFiles.addLayout(self.horizontalLayout_13, 1, 0, 1, 1)

        self.label_36 = QLabel(self.tab_Fit_EY)
        self.label_36.setObjectName(u"label_36")

        self.gridLayout_txtFiles.addWidget(self.label_36, 1, 2, 1, 1)

        self.QTextEdit_FitResult_EY = QTextEdit(self.tab_Fit_EY)
        self.QTextEdit_FitResult_EY.setObjectName(u"QTextEdit_FitResult_EY")
        self.QTextEdit_FitResult_EY.setLineWrapMode(QTextEdit.NoWrap)
        self.QTextEdit_FitResult_EY.setReadOnly(True)

        self.gridLayout_txtFiles.addWidget(self.QTextEdit_FitResult_EY, 2, 2, 1, 1)

        self.textEdit_gamma = QTextEdit(self.tab_Fit_EY)
        self.textEdit_gamma.setObjectName(u"textEdit_gamma")
        self.textEdit_gamma.setLineWrapMode(QTextEdit.NoWrap)
        self.textEdit_gamma.setReadOnly(True)

        self.gridLayout_txtFiles.addWidget(self.textEdit_gamma, 2, 0, 1, 1)

        self.line_3 = QFrame(self.tab_Fit_EY)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_txtFiles.addWidget(self.line_3, 0, 0, 1, 1)

        self.line_5 = QFrame(self.tab_Fit_EY)
        self.line_5.setObjectName(u"line_5")
        self.line_5.setFrameShape(QFrame.Shape.VLine)
        self.line_5.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_txtFiles.addWidget(self.line_5, 0, 1, 3, 1)

        self.gridLayout_txtFiles.setColumnStretch(0, 1)
        self.gridLayout_txtFiles.setColumnStretch(2, 2)

        self.gridLayout_3.addLayout(self.gridLayout_txtFiles, 16, 0, 1, 6)

        self.doubleSpinBox_EYFit_n = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYFit_n.setObjectName(u"doubleSpinBox_EYFit_n")
        palette39 = QPalette()
        palette39.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette39.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette39.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYFit_n.setPalette(palette39)
        self.doubleSpinBox_EYFit_n.setFrame(False)
        self.doubleSpinBox_EYFit_n.setReadOnly(True)
        self.doubleSpinBox_EYFit_n.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYFit_n.setDecimals(5)
        self.doubleSpinBox_EYFit_n.setMinimum(-9999.000000000000000)
        self.doubleSpinBox_EYFit_n.setMaximum(1000000000.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_EYFit_n, 8, 3, 1, 1)

        self.doubleSpinBox_stddev_n = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_stddev_n.setObjectName(u"doubleSpinBox_stddev_n")
        palette40 = QPalette()
        palette40.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette40.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette40.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_stddev_n.setPalette(palette40)
        self.doubleSpinBox_stddev_n.setFrame(False)
        self.doubleSpinBox_stddev_n.setReadOnly(True)
        self.doubleSpinBox_stddev_n.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_stddev_n.setDecimals(5)
        self.doubleSpinBox_stddev_n.setMinimum(-999999.000000000000000)
        self.doubleSpinBox_stddev_n.setMaximum(9999999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_stddev_n, 8, 5, 1, 1)

        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.radioButton_EYinit_theo_gamma = QRadioButton(self.tab_Fit_EY)
        self.buttonGroup_3 = QButtonGroup(MainWindow)
        self.buttonGroup_3.setObjectName(u"buttonGroup_3")
        self.buttonGroup_3.addButton(self.radioButton_EYinit_theo_gamma)
        self.radioButton_EYinit_theo_gamma.setObjectName(u"radioButton_EYinit_theo_gamma")

        self.horizontalLayout_27.addWidget(self.radioButton_EYinit_theo_gamma)

        self.doubleSpinBox_EYinit_theo_gamma = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_theo_gamma.setObjectName(u"doubleSpinBox_EYinit_theo_gamma")
        palette41 = QPalette()
        palette41.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette41.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette41.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_theo_gamma.setPalette(palette41)
        self.doubleSpinBox_EYinit_theo_gamma.setFrame(False)
        self.doubleSpinBox_EYinit_theo_gamma.setReadOnly(True)
        self.doubleSpinBox_EYinit_theo_gamma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_theo_gamma.setKeyboardTracking(False)
        self.doubleSpinBox_EYinit_theo_gamma.setDecimals(5)
        self.doubleSpinBox_EYinit_theo_gamma.setMinimum(-9999.000000000000000)
        self.doubleSpinBox_EYinit_theo_gamma.setMaximum(9999.000000000000000)
        self.doubleSpinBox_EYinit_theo_gamma.setSingleStep(0.100000000000000)

        self.horizontalLayout_27.addWidget(self.doubleSpinBox_EYinit_theo_gamma)

        self.radioButton_EYinit_man_gamma = QRadioButton(self.tab_Fit_EY)
        self.buttonGroup_3.addButton(self.radioButton_EYinit_man_gamma)
        self.radioButton_EYinit_man_gamma.setObjectName(u"radioButton_EYinit_man_gamma")
        self.radioButton_EYinit_man_gamma.setChecked(True)

        self.horizontalLayout_27.addWidget(self.radioButton_EYinit_man_gamma)

        self.doubleSpinBox_EYinit_man_gamma = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_man_gamma.setObjectName(u"doubleSpinBox_EYinit_man_gamma")
        palette42 = QPalette()
        palette42.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette42.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette42.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_man_gamma.setPalette(palette42)
        self.doubleSpinBox_EYinit_man_gamma.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_man_gamma.setDecimals(5)
        self.doubleSpinBox_EYinit_man_gamma.setMinimum(-9999.000000000000000)
        self.doubleSpinBox_EYinit_man_gamma.setMaximum(9999.000000000000000)
        self.doubleSpinBox_EYinit_man_gamma.setSingleStep(0.100000000000000)

        self.horizontalLayout_27.addWidget(self.doubleSpinBox_EYinit_man_gamma)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_27.addItem(self.horizontalSpacer)

        self.horizontalLayout_27.setStretch(1, 1)
        self.horizontalLayout_27.setStretch(3, 1)
        self.horizontalLayout_27.setStretch(4, 5)

        self.gridLayout_3.addLayout(self.horizontalLayout_27, 9, 1, 1, 2)

        self.horizontalSlider_manual_pc = QSlider(self.tab_Fit_EY)
        self.horizontalSlider_manual_pc.setObjectName(u"horizontalSlider_manual_pc")
        self.horizontalSlider_manual_pc.setEnabled(True)
        self.horizontalSlider_manual_pc.setMinimum(0)
        self.horizontalSlider_manual_pc.setMaximum(1000)
        self.horizontalSlider_manual_pc.setSingleStep(10)
        self.horizontalSlider_manual_pc.setPageStep(100)
        self.horizontalSlider_manual_pc.setValue(500)
        self.horizontalSlider_manual_pc.setTracking(True)
        self.horizontalSlider_manual_pc.setOrientation(Qt.Horizontal)
        self.horizontalSlider_manual_pc.setTickPosition(QSlider.NoTicks)

        self.gridLayout_3.addWidget(self.horizontalSlider_manual_pc, 7, 2, 1, 1)

        self.doubleSpinBox_pc = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_pc.setObjectName(u"doubleSpinBox_pc")
        palette43 = QPalette()
        palette43.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette43.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette43.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_pc.setPalette(palette43)
        self.doubleSpinBox_pc.setWrapping(True)
        self.doubleSpinBox_pc.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_pc.setKeyboardTracking(True)
        self.doubleSpinBox_pc.setDecimals(5)
        self.doubleSpinBox_pc.setMinimum(0.000000000000000)
        self.doubleSpinBox_pc.setMaximum(1.000000000000000)
        self.doubleSpinBox_pc.setSingleStep(0.010000000000000)
        self.doubleSpinBox_pc.setValue(0.500000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_pc, 7, 1, 1, 1)

        self.doubleSpinBox_EYFit_pc = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYFit_pc.setObjectName(u"doubleSpinBox_EYFit_pc")
        palette44 = QPalette()
        palette44.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette44.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette44.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYFit_pc.setPalette(palette44)
        self.doubleSpinBox_EYFit_pc.setFrame(False)
        self.doubleSpinBox_EYFit_pc.setReadOnly(True)
        self.doubleSpinBox_EYFit_pc.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYFit_pc.setDecimals(5)
        self.doubleSpinBox_EYFit_pc.setMinimum(-999.000000000000000)
        self.doubleSpinBox_EYFit_pc.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_EYFit_pc, 7, 3, 1, 1)

        self.doubleSpinBox_EYFit_fc = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYFit_fc.setObjectName(u"doubleSpinBox_EYFit_fc")
        palette45 = QPalette()
        palette45.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette45.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette45.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYFit_fc.setPalette(palette45)
        self.doubleSpinBox_EYFit_fc.setFrame(False)
        self.doubleSpinBox_EYFit_fc.setReadOnly(True)
        self.doubleSpinBox_EYFit_fc.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYFit_fc.setDecimals(5)
        self.doubleSpinBox_EYFit_fc.setMinimum(-999.000000000000000)
        self.doubleSpinBox_EYFit_fc.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_EYFit_fc, 6, 3, 1, 1)

        self.doubleSpinBox_stddev_ey_fc = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_stddev_ey_fc.setObjectName(u"doubleSpinBox_stddev_ey_fc")
        palette46 = QPalette()
        palette46.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette46.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette46.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_stddev_ey_fc.setPalette(palette46)
        self.doubleSpinBox_stddev_ey_fc.setFrame(False)
        self.doubleSpinBox_stddev_ey_fc.setReadOnly(True)
        self.doubleSpinBox_stddev_ey_fc.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_stddev_ey_fc.setDecimals(5)
        self.doubleSpinBox_stddev_ey_fc.setMinimum(-999.000000000000000)
        self.doubleSpinBox_stddev_ey_fc.setMaximum(999.000000000000000)

        self.gridLayout_3.addWidget(self.doubleSpinBox_stddev_ey_fc, 6, 5, 1, 1)

        self.label_pm_8 = QLabel(self.tab_Fit_EY)
        self.label_pm_8.setObjectName(u"label_pm_8")
        palette47 = QPalette()
        palette47.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush2)
        palette47.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush2)
        palette47.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        self.label_pm_8.setPalette(palette47)
        self.label_pm_8.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_pm_8, 7, 4, 1, 1)

        self.label_6 = QLabel(self.tab_Fit_EY)
        self.label_6.setObjectName(u"label_6")
        palette48 = QPalette()
        palette48.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        palette48.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette48.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.ButtonText, brush)
        palette48.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        palette48.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette48.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.ButtonText, brush)
        palette48.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush1)
        palette48.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        palette48.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ButtonText, brush1)
        self.label_6.setPalette(palette48)
        self.label_6.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.gridLayout_3.addWidget(self.label_6, 5, 1, 1, 2)

        self.pushButton_saveToArgand = QPushButton(self.tab_Fit_EY)
        self.pushButton_saveToArgand.setObjectName(u"pushButton_saveToArgand")
        font12 = QFont()
        font12.setPointSize(10)
        self.pushButton_saveToArgand.setFont(font12)

        self.gridLayout_3.addWidget(self.pushButton_saveToArgand, 15, 4, 1, 2)

        self.pushButton_set_fitParam_for_manual = QPushButton(self.tab_Fit_EY)
        self.pushButton_set_fitParam_for_manual.setObjectName(u"pushButton_set_fitParam_for_manual")
        sizePolicy1.setHeightForWidth(self.pushButton_set_fitParam_for_manual.sizePolicy().hasHeightForWidth())
        self.pushButton_set_fitParam_for_manual.setSizePolicy(sizePolicy1)
        font13 = QFont()
        font13.setPointSize(10)
        font13.setBold(False)
        font13.setItalic(False)
        self.pushButton_set_fitParam_for_manual.setFont(font13)

        self.gridLayout_3.addWidget(self.pushButton_set_fitParam_for_manual, 15, 3, 1, 1)

        self.horizontalLayout_28 = QHBoxLayout()
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.label_sr_from_gamma = QLabel(self.tab_Fit_EY)
        self.label_sr_from_gamma.setObjectName(u"label_sr_from_gamma")

        self.horizontalLayout_28.addWidget(self.label_sr_from_gamma)

        self.doubleSpinBox_EYinit_theo_SR = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_theo_SR.setObjectName(u"doubleSpinBox_EYinit_theo_SR")
        palette49 = QPalette()
        palette49.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette49.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette49.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_theo_SR.setPalette(palette49)
        self.doubleSpinBox_EYinit_theo_SR.setFrame(False)
        self.doubleSpinBox_EYinit_theo_SR.setReadOnly(True)
        self.doubleSpinBox_EYinit_theo_SR.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_theo_SR.setKeyboardTracking(False)
        self.doubleSpinBox_EYinit_theo_SR.setDecimals(5)
        self.doubleSpinBox_EYinit_theo_SR.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_theo_SR.setMaximum(10.000000000000000)
        self.doubleSpinBox_EYinit_theo_SR.setSingleStep(0.100000000000000)

        self.horizontalLayout_28.addWidget(self.doubleSpinBox_EYinit_theo_SR)

        self.label_si = QLabel(self.tab_Fit_EY)
        self.label_si.setObjectName(u"label_si")
        sizePolicy6.setHeightForWidth(self.label_si.sizePolicy().hasHeightForWidth())
        self.label_si.setSizePolicy(sizePolicy6)
        self.label_si.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_28.addWidget(self.label_si)

        self.doubleSpinBox_EYinit_abs_si = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_abs_si.setObjectName(u"doubleSpinBox_EYinit_abs_si")
        palette50 = QPalette()
        palette50.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette50.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette50.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_abs_si.setPalette(palette50)
        self.doubleSpinBox_EYinit_abs_si.setFrame(False)
        self.doubleSpinBox_EYinit_abs_si.setReadOnly(True)
        self.doubleSpinBox_EYinit_abs_si.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_abs_si.setDecimals(5)
        self.doubleSpinBox_EYinit_abs_si.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_abs_si.setMaximum(10.000000000000000)
        self.doubleSpinBox_EYinit_abs_si.setValue(1.000000000000000)

        self.horizontalLayout_28.addWidget(self.doubleSpinBox_EYinit_abs_si)

        self.label_psi = QLabel(self.tab_Fit_EY)
        self.label_psi.setObjectName(u"label_psi")
        sizePolicy6.setHeightForWidth(self.label_psi.sizePolicy().hasHeightForWidth())
        self.label_psi.setSizePolicy(sizePolicy6)
        self.label_psi.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_28.addWidget(self.label_psi)

        self.doubleSpinBox_EYinit_Psi = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_Psi.setObjectName(u"doubleSpinBox_EYinit_Psi")
        palette51 = QPalette()
        palette51.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette51.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette51.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_Psi.setPalette(palette51)
        self.doubleSpinBox_EYinit_Psi.setFrame(False)
        self.doubleSpinBox_EYinit_Psi.setReadOnly(True)
        self.doubleSpinBox_EYinit_Psi.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_Psi.setDecimals(5)
        self.doubleSpinBox_EYinit_Psi.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_Psi.setMaximum(10.000000000000000)

        self.horizontalLayout_28.addWidget(self.doubleSpinBox_EYinit_Psi)

        self.label_Q0 = QLabel(self.tab_Fit_EY)
        self.label_Q0.setObjectName(u"label_Q0")
        self.label_Q0.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_28.addWidget(self.label_Q0)

        self.doubleSpinBox_EYinit_Q0 = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_Q0.setObjectName(u"doubleSpinBox_EYinit_Q0")
        palette52 = QPalette()
        palette52.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette52.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette52.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_Q0.setPalette(palette52)
        self.doubleSpinBox_EYinit_Q0.setFrame(False)
        self.doubleSpinBox_EYinit_Q0.setReadOnly(True)
        self.doubleSpinBox_EYinit_Q0.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_Q0.setDecimals(5)
        self.doubleSpinBox_EYinit_Q0.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_Q0.setMaximum(10.000000000000000)

        self.horizontalLayout_28.addWidget(self.doubleSpinBox_EYinit_Q0)

        self.label_QH = QLabel(self.tab_Fit_EY)
        self.label_QH.setObjectName(u"label_QH")
        self.label_QH.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_28.addWidget(self.label_QH)

        self.doubleSpinBox_EYinit_QH = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_QH.setObjectName(u"doubleSpinBox_EYinit_QH")
        palette53 = QPalette()
        palette53.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette53.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette53.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_QH.setPalette(palette53)
        self.doubleSpinBox_EYinit_QH.setFrame(False)
        self.doubleSpinBox_EYinit_QH.setReadOnly(True)
        self.doubleSpinBox_EYinit_QH.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_QH.setDecimals(5)
        self.doubleSpinBox_EYinit_QH.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_QH.setMaximum(10.000000000000000)

        self.horizontalLayout_28.addWidget(self.doubleSpinBox_EYinit_QH)


        self.gridLayout_3.addLayout(self.horizontalLayout_28, 10, 0, 1, 3)

        self.horizontalLayout_33 = QHBoxLayout()
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.label_sr_from_gamma_fitResult = QLabel(self.tab_Fit_EY)
        self.label_sr_from_gamma_fitResult.setObjectName(u"label_sr_from_gamma_fitResult")

        self.horizontalLayout_33.addWidget(self.label_sr_from_gamma_fitResult)

        self.doubleSpinBox_EYinit_theo_SR_fitResult = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setObjectName(u"doubleSpinBox_EYinit_theo_SR_fitResult")
        palette54 = QPalette()
        palette54.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette54.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette54.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setPalette(palette54)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setFrame(False)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setReadOnly(True)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setKeyboardTracking(False)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setDecimals(5)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setMaximum(10.000000000000000)
        self.doubleSpinBox_EYinit_theo_SR_fitResult.setSingleStep(0.100000000000000)

        self.horizontalLayout_33.addWidget(self.doubleSpinBox_EYinit_theo_SR_fitResult)

        self.label_si_fitResult = QLabel(self.tab_Fit_EY)
        self.label_si_fitResult.setObjectName(u"label_si_fitResult")
        sizePolicy6.setHeightForWidth(self.label_si_fitResult.sizePolicy().hasHeightForWidth())
        self.label_si_fitResult.setSizePolicy(sizePolicy6)
        self.label_si_fitResult.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_33.addWidget(self.label_si_fitResult)

        self.doubleSpinBox_EYinit_abs_si_fitResult = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setObjectName(u"doubleSpinBox_EYinit_abs_si_fitResult")
        palette55 = QPalette()
        palette55.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette55.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette55.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setPalette(palette55)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setFrame(False)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setReadOnly(True)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setDecimals(5)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setMaximum(10.000000000000000)
        self.doubleSpinBox_EYinit_abs_si_fitResult.setValue(1.000000000000000)

        self.horizontalLayout_33.addWidget(self.doubleSpinBox_EYinit_abs_si_fitResult)

        self.label_psi_fitResult = QLabel(self.tab_Fit_EY)
        self.label_psi_fitResult.setObjectName(u"label_psi_fitResult")
        sizePolicy6.setHeightForWidth(self.label_psi_fitResult.sizePolicy().hasHeightForWidth())
        self.label_psi_fitResult.setSizePolicy(sizePolicy6)
        self.label_psi_fitResult.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_33.addWidget(self.label_psi_fitResult)

        self.doubleSpinBox_EYinit_Psi_fitResult = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_Psi_fitResult.setObjectName(u"doubleSpinBox_EYinit_Psi_fitResult")
        palette56 = QPalette()
        palette56.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette56.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette56.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_Psi_fitResult.setPalette(palette56)
        self.doubleSpinBox_EYinit_Psi_fitResult.setFrame(False)
        self.doubleSpinBox_EYinit_Psi_fitResult.setReadOnly(True)
        self.doubleSpinBox_EYinit_Psi_fitResult.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_Psi_fitResult.setDecimals(5)
        self.doubleSpinBox_EYinit_Psi_fitResult.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_Psi_fitResult.setMaximum(10.000000000000000)

        self.horizontalLayout_33.addWidget(self.doubleSpinBox_EYinit_Psi_fitResult)

        self.label_Q0_fitResult = QLabel(self.tab_Fit_EY)
        self.label_Q0_fitResult.setObjectName(u"label_Q0_fitResult")
        self.label_Q0_fitResult.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_33.addWidget(self.label_Q0_fitResult)

        self.doubleSpinBox_EYinit_Q0_fitResult = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_Q0_fitResult.setObjectName(u"doubleSpinBox_EYinit_Q0_fitResult")
        palette57 = QPalette()
        palette57.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette57.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette57.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_Q0_fitResult.setPalette(palette57)
        self.doubleSpinBox_EYinit_Q0_fitResult.setFrame(False)
        self.doubleSpinBox_EYinit_Q0_fitResult.setReadOnly(True)
        self.doubleSpinBox_EYinit_Q0_fitResult.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_Q0_fitResult.setDecimals(5)
        self.doubleSpinBox_EYinit_Q0_fitResult.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_Q0_fitResult.setMaximum(10.000000000000000)

        self.horizontalLayout_33.addWidget(self.doubleSpinBox_EYinit_Q0_fitResult)

        self.label_QH_fitResult = QLabel(self.tab_Fit_EY)
        self.label_QH_fitResult.setObjectName(u"label_QH_fitResult")
        self.label_QH_fitResult.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_33.addWidget(self.label_QH_fitResult)

        self.doubleSpinBox_EYinit_QH_fitResult = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_QH_fitResult.setObjectName(u"doubleSpinBox_EYinit_QH_fitResult")
        palette58 = QPalette()
        palette58.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush2)
        palette58.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush2)
        palette58.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_QH_fitResult.setPalette(palette58)
        self.doubleSpinBox_EYinit_QH_fitResult.setFrame(False)
        self.doubleSpinBox_EYinit_QH_fitResult.setReadOnly(True)
        self.doubleSpinBox_EYinit_QH_fitResult.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_QH_fitResult.setDecimals(5)
        self.doubleSpinBox_EYinit_QH_fitResult.setMinimum(-10.000000000000000)
        self.doubleSpinBox_EYinit_QH_fitResult.setMaximum(10.000000000000000)

        self.horizontalLayout_33.addWidget(self.doubleSpinBox_EYinit_QH_fitResult)


        self.gridLayout_3.addLayout(self.horizontalLayout_33, 11, 0, 1, 3)

        self.horizontalLayout_31 = QHBoxLayout()
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.radioButton_EYinit_man_SR = QRadioButton(self.tab_Fit_EY)
        self.buttonGroup_3.addButton(self.radioButton_EYinit_man_SR)
        self.radioButton_EYinit_man_SR.setObjectName(u"radioButton_EYinit_man_SR")
        self.radioButton_EYinit_man_SR.setChecked(False)

        self.horizontalLayout_31.addWidget(self.radioButton_EYinit_man_SR)

        self.doubleSpinBox_EYinit_man_SR = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_man_SR.setObjectName(u"doubleSpinBox_EYinit_man_SR")
        palette59 = QPalette()
        palette59.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette59.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette59.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_man_SR.setPalette(palette59)
        self.doubleSpinBox_EYinit_man_SR.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_man_SR.setDecimals(5)
        self.doubleSpinBox_EYinit_man_SR.setMinimum(-9999.000000000000000)
        self.doubleSpinBox_EYinit_man_SR.setMaximum(9999.000000000000000)
        self.doubleSpinBox_EYinit_man_SR.setSingleStep(0.100000000000000)
        self.doubleSpinBox_EYinit_man_SR.setValue(1.000000000000000)

        self.horizontalLayout_31.addWidget(self.doubleSpinBox_EYinit_man_SR)

        self.horizontalSpacer_20 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_31.addItem(self.horizontalSpacer_20)


        self.gridLayout_3.addLayout(self.horizontalLayout_31, 12, 1, 1, 2)

        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.checkBox_eyfit_fitPc = QCheckBox(self.tab_Fit_EY)
        self.checkBox_eyfit_fitPc.setObjectName(u"checkBox_eyfit_fitPc")
        self.checkBox_eyfit_fitPc.setLayoutDirection(Qt.LeftToRight)
        self.checkBox_eyfit_fitPc.setChecked(True)

        self.horizontalLayout_23.addWidget(self.checkBox_eyfit_fitPc)

        self.label_44 = QLabel(self.tab_Fit_EY)
        self.label_44.setObjectName(u"label_44")

        self.horizontalLayout_23.addWidget(self.label_44)

        self.horizontalLayout_23.setStretch(1, 10)

        self.gridLayout_3.addLayout(self.horizontalLayout_23, 7, 0, 1, 1)

        self.horizontalLayout_34 = QHBoxLayout()
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.checkBox_eyfit_fitFc = QCheckBox(self.tab_Fit_EY)
        self.checkBox_eyfit_fitFc.setObjectName(u"checkBox_eyfit_fitFc")
        font14 = QFont()
        font14.setKerning(True)
        self.checkBox_eyfit_fitFc.setFont(font14)
        self.checkBox_eyfit_fitFc.setLayoutDirection(Qt.LeftToRight)
        self.checkBox_eyfit_fitFc.setChecked(True)

        self.horizontalLayout_34.addWidget(self.checkBox_eyfit_fitFc)

        self.label_46 = QLabel(self.tab_Fit_EY)
        self.label_46.setObjectName(u"label_46")

        self.horizontalLayout_34.addWidget(self.label_46)

        self.horizontalLayout_34.setStretch(1, 10)

        self.gridLayout_3.addLayout(self.horizontalLayout_34, 6, 0, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.doubleSpinBox_ndp_delta_p = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_ndp_delta_p.setObjectName(u"doubleSpinBox_ndp_delta_p")
        self.doubleSpinBox_ndp_delta_p.setReadOnly(False)
        self.doubleSpinBox_ndp_delta_p.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ndp_delta_p.setKeyboardTracking(False)
        self.doubleSpinBox_ndp_delta_p.setDecimals(5)
        self.doubleSpinBox_ndp_delta_p.setMinimum(-9999999.000000000000000)
        self.doubleSpinBox_ndp_delta_p.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ndp_delta_p.setSingleStep(0.100000000000000)
        self.doubleSpinBox_ndp_delta_p.setValue(0.000000000000000)

        self.horizontalLayout_4.addWidget(self.doubleSpinBox_ndp_delta_p)

        self.doubleSpinBox_ndp_delta_d = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_ndp_delta_d.setObjectName(u"doubleSpinBox_ndp_delta_d")
        self.doubleSpinBox_ndp_delta_d.setReadOnly(False)
        self.doubleSpinBox_ndp_delta_d.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ndp_delta_d.setKeyboardTracking(False)
        self.doubleSpinBox_ndp_delta_d.setDecimals(5)
        self.doubleSpinBox_ndp_delta_d.setMinimum(-999.000000000000000)
        self.doubleSpinBox_ndp_delta_d.setMaximum(999.000000000000000)
        self.doubleSpinBox_ndp_delta_d.setSingleStep(0.100000000000000)
        self.doubleSpinBox_ndp_delta_d.setValue(0.000000000000000)

        self.horizontalLayout_4.addWidget(self.doubleSpinBox_ndp_delta_d)

        self.label_delta = QLabel(self.tab_Fit_EY)
        self.label_delta.setObjectName(u"label_delta")
        sizePolicy6.setHeightForWidth(self.label_delta.sizePolicy().hasHeightForWidth())
        self.label_delta.setSizePolicy(sizePolicy6)
        self.label_delta.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_delta)

        self.doubleSpinBox_EYinit_Delta = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_EYinit_Delta.setObjectName(u"doubleSpinBox_EYinit_Delta")
        palette60 = QPalette()
        palette60.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        palette60.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette60.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush1)
        self.doubleSpinBox_EYinit_Delta.setPalette(palette60)
        self.doubleSpinBox_EYinit_Delta.setFrame(False)
        self.doubleSpinBox_EYinit_Delta.setReadOnly(True)
        self.doubleSpinBox_EYinit_Delta.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_EYinit_Delta.setKeyboardTracking(False)
        self.doubleSpinBox_EYinit_Delta.setDecimals(5)
        self.doubleSpinBox_EYinit_Delta.setMinimum(-9999.000000000000000)
        self.doubleSpinBox_EYinit_Delta.setMaximum(9999.000000000000000)
        self.doubleSpinBox_EYinit_Delta.setSingleStep(0.100000000000000)

        self.horizontalLayout_4.addWidget(self.doubleSpinBox_EYinit_Delta)

        self.label_E_Bragg_2 = QLabel(self.tab_Fit_EY)
        self.label_E_Bragg_2.setObjectName(u"label_E_Bragg_2")
        self.label_E_Bragg_2.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_E_Bragg_2)

        self.doubleSpinBox_ndp_EBragg = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_ndp_EBragg.setObjectName(u"doubleSpinBox_ndp_EBragg")
        self.doubleSpinBox_ndp_EBragg.setFrame(False)
        self.doubleSpinBox_ndp_EBragg.setReadOnly(True)
        self.doubleSpinBox_ndp_EBragg.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ndp_EBragg.setKeyboardTracking(False)
        self.doubleSpinBox_ndp_EBragg.setDecimals(2)
        self.doubleSpinBox_ndp_EBragg.setMinimum(0.000000000000000)
        self.doubleSpinBox_ndp_EBragg.setMaximum(99999.000000000000000)
        self.doubleSpinBox_ndp_EBragg.setSingleStep(10.000000000000000)
        self.doubleSpinBox_ndp_EBragg.setValue(0.000000000000000)

        self.horizontalLayout_4.addWidget(self.doubleSpinBox_ndp_EBragg)

        self.label_E_Kin_2 = QLabel(self.tab_Fit_EY)
        self.label_E_Kin_2.setObjectName(u"label_E_Kin_2")
        self.label_E_Kin_2.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_E_Kin_2)

        self.doubleSpinBox_ndp_Ekin = QDoubleSpinBox(self.tab_Fit_EY)
        self.doubleSpinBox_ndp_Ekin.setObjectName(u"doubleSpinBox_ndp_Ekin")
        self.doubleSpinBox_ndp_Ekin.setFrame(False)
        self.doubleSpinBox_ndp_Ekin.setReadOnly(True)
        self.doubleSpinBox_ndp_Ekin.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_ndp_Ekin.setKeyboardTracking(False)
        self.doubleSpinBox_ndp_Ekin.setDecimals(2)
        self.doubleSpinBox_ndp_Ekin.setMinimum(-999999.000000000000000)
        self.doubleSpinBox_ndp_Ekin.setMaximum(9999999.000000000000000)
        self.doubleSpinBox_ndp_Ekin.setSingleStep(0.000000000000000)

        self.horizontalLayout_4.addWidget(self.doubleSpinBox_ndp_Ekin)

        self.horizontalSpacer_15 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_15)


        self.gridLayout_3.addLayout(self.horizontalLayout_4, 1, 0, 1, 6)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.radioButton_DQ_approx = QRadioButton(self.tab_Fit_EY)
        self.radioButton_DQ_approx.setObjectName(u"radioButton_DQ_approx")

        self.horizontalLayout_9.addWidget(self.radioButton_DQ_approx)

        self.label_3 = QLabel(self.tab_Fit_EY)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_9.addWidget(self.label_3)

        self.comboBox_NonDipolar_Element = QComboBox(self.tab_Fit_EY)
        self.comboBox_NonDipolar_Element.setObjectName(u"comboBox_NonDipolar_Element")

        self.horizontalLayout_9.addWidget(self.comboBox_NonDipolar_Element)

        self.label_21 = QLabel(self.tab_Fit_EY)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_9.addWidget(self.label_21)

        self.spinBox_NonDipolar_Element_Z = QSpinBox(self.tab_Fit_EY)
        self.spinBox_NonDipolar_Element_Z.setObjectName(u"spinBox_NonDipolar_Element_Z")
        self.spinBox_NonDipolar_Element_Z.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox_NonDipolar_Element_Z.setMaximum(101)
        self.spinBox_NonDipolar_Element_Z.setValue(1)

        self.horizontalLayout_9.addWidget(self.spinBox_NonDipolar_Element_Z)

        self.label_20 = QLabel(self.tab_Fit_EY)
        self.label_20.setObjectName(u"label_20")

        self.horizontalLayout_9.addWidget(self.label_20)

        self.comboBox_NonDipolar_Shells = QComboBox(self.tab_Fit_EY)
        self.comboBox_NonDipolar_Shells.setObjectName(u"comboBox_NonDipolar_Shells")

        self.horizontalLayout_9.addWidget(self.comboBox_NonDipolar_Shells)

        self.label_34 = QLabel(self.tab_Fit_EY)
        self.label_34.setObjectName(u"label_34")

        self.horizontalLayout_9.addWidget(self.label_34)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_5)


        self.gridLayout_3.addLayout(self.horizontalLayout_9, 0, 0, 1, 6)

        self.line_2 = QFrame(self.tab_Fit_EY)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_3.addWidget(self.line_2, 4, 0, 1, 2)

        self.radioButton_D_approx = QRadioButton(self.tab_Fit_EY)
        self.radioButton_D_approx.setObjectName(u"radioButton_D_approx")
        self.radioButton_D_approx.setChecked(True)

        self.gridLayout_3.addWidget(self.radioButton_D_approx, 3, 0, 1, 2)

        self.verticalLayout_fit_ey = QVBoxLayout()
        self.verticalLayout_fit_ey.setObjectName(u"verticalLayout_fit_ey")
        self.verticalLayout_fit_ey.setSizeConstraint(QLayout.SetDefaultConstraint)

        self.gridLayout_3.addLayout(self.verticalLayout_fit_ey, 0, 6, 17, 1)

        self.line_10 = QFrame(self.tab_Fit_EY)
        self.line_10.setObjectName(u"line_10")
        self.line_10.setFrameShape(QFrame.Shape.HLine)
        self.line_10.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_3.addWidget(self.line_10, 2, 2, 1, 4)

        self.gridLayout_3.setColumnStretch(0, 1)
        self.gridLayout_3.setColumnStretch(1, 1)
        self.gridLayout_3.setColumnStretch(2, 5)
        self.gridLayout_3.setColumnStretch(3, 1)
        self.gridLayout_3.setColumnStretch(5, 1)
        self.gridLayout_3.setColumnStretch(6, 20)

        self.verticalLayout_2.addLayout(self.gridLayout_3)

        self.tab_Main.addTab(self.tab_Fit_EY, "")
        self.tab_Argand = QWidget()
        self.tab_Argand.setObjectName(u"tab_Argand")
        self.horizontalLayout = QHBoxLayout(self.tab_Argand)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout_14 = QGridLayout()
        self.gridLayout_14.setObjectName(u"gridLayout_14")
        self.gridLayout_14.setVerticalSpacing(6)
        self.label_ArgandVersion = QLabel(self.tab_Argand)
        self.label_ArgandVersion.setObjectName(u"label_ArgandVersion")
        self.label_ArgandVersion.setEnabled(False)
        self.label_ArgandVersion.setAlignment(Qt.AlignCenter)

        self.gridLayout_14.addWidget(self.label_ArgandVersion, 1, 10, 1, 2)

        self.doubleSpinBox_Argand_pcB = QDoubleSpinBox(self.tab_Argand)
        self.doubleSpinBox_Argand_pcB.setObjectName(u"doubleSpinBox_Argand_pcB")
        self.doubleSpinBox_Argand_pcB.setEnabled(False)
        self.doubleSpinBox_Argand_pcB.setFrame(False)
        self.doubleSpinBox_Argand_pcB.setReadOnly(True)
        self.doubleSpinBox_Argand_pcB.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_Argand_pcB.setDecimals(4)
        self.doubleSpinBox_Argand_pcB.setMaximum(1.000000000000000)
        self.doubleSpinBox_Argand_pcB.setValue(0.300000000000000)

        self.gridLayout_14.addWidget(self.doubleSpinBox_Argand_pcB, 3, 7, 1, 1)

        self.pushButton_Argand_Remove = QPushButton(self.tab_Argand)
        self.pushButton_Argand_Remove.setObjectName(u"pushButton_Argand_Remove")
        self.pushButton_Argand_Remove.setEnabled(True)

        self.gridLayout_14.addWidget(self.pushButton_Argand_Remove, 1, 1, 1, 1)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_14.addItem(self.horizontalSpacer_7, 1, 3, 1, 1)

        self.checkBox_Argand_display_group_errorBars = QCheckBox(self.tab_Argand)
        self.checkBox_Argand_display_group_errorBars.setObjectName(u"checkBox_Argand_display_group_errorBars")
        self.checkBox_Argand_display_group_errorBars.setChecked(True)

        self.gridLayout_14.addWidget(self.checkBox_Argand_display_group_errorBars, 4, 0, 1, 1)

        self.pushButton_Argand_AddGroup = QPushButton(self.tab_Argand)
        self.pushButton_Argand_AddGroup.setObjectName(u"pushButton_Argand_AddGroup")
        self.pushButton_Argand_AddGroup.setEnabled(True)

        self.gridLayout_14.addWidget(self.pushButton_Argand_AddGroup, 1, 0, 1, 1)

        self.checkBox_Argand_display_originVectors = QCheckBox(self.tab_Argand)
        self.checkBox_Argand_display_originVectors.setObjectName(u"checkBox_Argand_display_originVectors")
        self.checkBox_Argand_display_originVectors.setChecked(True)

        self.gridLayout_14.addWidget(self.checkBox_Argand_display_originVectors, 4, 1, 1, 1)

        self.doubleSpinBox_Argand_pcA = QDoubleSpinBox(self.tab_Argand)
        self.doubleSpinBox_Argand_pcA.setObjectName(u"doubleSpinBox_Argand_pcA")
        self.doubleSpinBox_Argand_pcA.setEnabled(False)
        self.doubleSpinBox_Argand_pcA.setButtonSymbols(QAbstractSpinBox.PlusMinus)
        self.doubleSpinBox_Argand_pcA.setDecimals(4)
        self.doubleSpinBox_Argand_pcA.setMaximum(1.000000000000000)
        self.doubleSpinBox_Argand_pcA.setSingleStep(0.010000000000000)
        self.doubleSpinBox_Argand_pcA.setValue(0.300000000000000)

        self.gridLayout_14.addWidget(self.doubleSpinBox_Argand_pcA, 3, 6, 1, 1)

        self.label_23 = QLabel(self.tab_Argand)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setEnabled(False)
        self.label_23.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.gridLayout_14.addWidget(self.label_23, 2, 6, 1, 1)

        self.label_28 = QLabel(self.tab_Argand)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setEnabled(False)
        self.label_28.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.label_28, 4, 5, 1, 1)

        self.doubleSpinBox_Argand_nB = QDoubleSpinBox(self.tab_Argand)
        self.doubleSpinBox_Argand_nB.setObjectName(u"doubleSpinBox_Argand_nB")
        self.doubleSpinBox_Argand_nB.setEnabled(False)
        self.doubleSpinBox_Argand_nB.setFrame(False)
        self.doubleSpinBox_Argand_nB.setReadOnly(True)
        self.doubleSpinBox_Argand_nB.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_Argand_nB.setMaximum(1.000000000000000)
        self.doubleSpinBox_Argand_nB.setSingleStep(0.100000000000000)
        self.doubleSpinBox_Argand_nB.setValue(0.500000000000000)

        self.gridLayout_14.addWidget(self.doubleSpinBox_Argand_nB, 5, 7, 1, 1)

        self.doubleSpinBox_Argand_fcA = QDoubleSpinBox(self.tab_Argand)
        self.doubleSpinBox_Argand_fcA.setObjectName(u"doubleSpinBox_Argand_fcA")
        self.doubleSpinBox_Argand_fcA.setEnabled(False)
        self.doubleSpinBox_Argand_fcA.setButtonSymbols(QAbstractSpinBox.PlusMinus)
        self.doubleSpinBox_Argand_fcA.setDecimals(4)
        self.doubleSpinBox_Argand_fcA.setMinimum(-99.000000000000000)
        self.doubleSpinBox_Argand_fcA.setMaximum(99.000000000000000)
        self.doubleSpinBox_Argand_fcA.setSingleStep(0.010000000000000)
        self.doubleSpinBox_Argand_fcA.setValue(1.000000000000000)

        self.gridLayout_14.addWidget(self.doubleSpinBox_Argand_fcA, 4, 6, 1, 1)

        self.label_24 = QLabel(self.tab_Argand)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setEnabled(False)
        self.label_24.setAlignment(Qt.AlignBottom|Qt.AlignHCenter)

        self.gridLayout_14.addWidget(self.label_24, 2, 7, 1, 1)

        self.label_25 = QLabel(self.tab_Argand)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setEnabled(False)
        self.label_25.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.label_25, 3, 5, 1, 1)

        self.doubleSpinBox_Argand_nA = QDoubleSpinBox(self.tab_Argand)
        self.doubleSpinBox_Argand_nA.setObjectName(u"doubleSpinBox_Argand_nA")
        self.doubleSpinBox_Argand_nA.setEnabled(False)
        self.doubleSpinBox_Argand_nA.setButtonSymbols(QAbstractSpinBox.PlusMinus)
        self.doubleSpinBox_Argand_nA.setMaximum(1.000000000000000)
        self.doubleSpinBox_Argand_nA.setSingleStep(0.050000000000000)
        self.doubleSpinBox_Argand_nA.setValue(0.500000000000000)

        self.gridLayout_14.addWidget(self.doubleSpinBox_Argand_nA, 5, 6, 1, 1)

        self.doubleSpinBox_Argand_fcB = QDoubleSpinBox(self.tab_Argand)
        self.doubleSpinBox_Argand_fcB.setObjectName(u"doubleSpinBox_Argand_fcB")
        self.doubleSpinBox_Argand_fcB.setEnabled(False)
        self.doubleSpinBox_Argand_fcB.setFrame(False)
        self.doubleSpinBox_Argand_fcB.setReadOnly(True)
        self.doubleSpinBox_Argand_fcB.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.doubleSpinBox_Argand_fcB.setDecimals(4)
        self.doubleSpinBox_Argand_fcB.setMinimum(-99.000000000000000)
        self.doubleSpinBox_Argand_fcB.setMaximum(99.000000000000000)
        self.doubleSpinBox_Argand_fcB.setValue(1.000000000000000)

        self.gridLayout_14.addWidget(self.doubleSpinBox_Argand_fcB, 4, 7, 1, 1)

        self.label_26 = QLabel(self.tab_Argand)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setEnabled(False)
        self.label_26.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.label_26, 5, 5, 1, 1)

        self.checkBox_Argand_display_errorBars = QCheckBox(self.tab_Argand)
        self.checkBox_Argand_display_errorBars.setObjectName(u"checkBox_Argand_display_errorBars")
        font15 = QFont()
        font15.setFamilies([u"Ubuntu"])
        self.checkBox_Argand_display_errorBars.setFont(font15)
        self.checkBox_Argand_display_errorBars.setChecked(True)

        self.gridLayout_14.addWidget(self.checkBox_Argand_display_errorBars, 5, 0, 1, 1)

        self.checkBox_displayLabels = QCheckBox(self.tab_Argand)
        self.checkBox_displayLabels.setObjectName(u"checkBox_displayLabels")
        self.checkBox_displayLabels.setChecked(False)

        self.gridLayout_14.addWidget(self.checkBox_displayLabels, 5, 1, 1, 1)

        self.pushButton_GpBySlice = QPushButton(self.tab_Argand)
        self.pushButton_GpBySlice.setObjectName(u"pushButton_GpBySlice")

        self.gridLayout_14.addWidget(self.pushButton_GpBySlice, 3, 1, 1, 1)

        self.pushButton_Argand_removeAll = QPushButton(self.tab_Argand)
        self.pushButton_Argand_removeAll.setObjectName(u"pushButton_Argand_removeAll")

        self.gridLayout_14.addWidget(self.pushButton_Argand_removeAll, 2, 1, 1, 1)

        self.pushButton_Argand_ManualValues = QPushButton(self.tab_Argand)
        self.pushButton_Argand_ManualValues.setObjectName(u"pushButton_Argand_ManualValues")
        self.pushButton_Argand_ManualValues.setEnabled(True)

        self.gridLayout_14.addWidget(self.pushButton_Argand_ManualValues, 3, 0, 1, 1)

        self.pushButton_Argand_AddDataset = QPushButton(self.tab_Argand)
        self.pushButton_Argand_AddDataset.setObjectName(u"pushButton_Argand_AddDataset")
        self.pushButton_Argand_AddDataset.setEnabled(True)

        self.gridLayout_14.addWidget(self.pushButton_Argand_AddDataset, 2, 0, 1, 1)

        self.line_6 = QFrame(self.tab_Argand)
        self.line_6.setObjectName(u"line_6")
        self.line_6.setFrameShape(QFrame.Shape.VLine)
        self.line_6.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_14.addWidget(self.line_6, 1, 4, 5, 1)

        self.line_7 = QFrame(self.tab_Argand)
        self.line_7.setObjectName(u"line_7")
        self.line_7.setFrameShape(QFrame.Shape.VLine)
        self.line_7.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_14.addWidget(self.line_7, 1, 8, 5, 1)

        self.spinBox_Pc_grid_lines = QSpinBox(self.tab_Argand)
        self.spinBox_Pc_grid_lines.setObjectName(u"spinBox_Pc_grid_lines")
        self.spinBox_Pc_grid_lines.setMaximum(1000)
        self.spinBox_Pc_grid_lines.setValue(20)

        self.gridLayout_14.addWidget(self.spinBox_Pc_grid_lines, 4, 11, 1, 1)

        self.label_liveFc = QLabel(self.tab_Argand)
        self.label_liveFc.setObjectName(u"label_liveFc")
        self.label_liveFc.setAlignment(Qt.AlignCenter)

        self.gridLayout_14.addWidget(self.label_liveFc, 3, 11, 1, 1)

        self.pushButton_Argand_Save = QPushButton(self.tab_Argand)
        self.pushButton_Argand_Save.setObjectName(u"pushButton_Argand_Save")

        self.gridLayout_14.addWidget(self.pushButton_Argand_Save, 1, 2, 1, 1)

        self.label_11 = QLabel(self.tab_Argand)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout_14.addWidget(self.label_11, 5, 10, 1, 1)

        self.label_27 = QLabel(self.tab_Argand)
        self.label_27.setObjectName(u"label_27")
        font16 = QFont()
        font16.setPointSize(12)
        self.label_27.setFont(font16)
        self.label_27.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.label_27, 2, 10, 2, 1)

        self.spinBox_Fc_grid_lines = QSpinBox(self.tab_Argand)
        self.spinBox_Fc_grid_lines.setObjectName(u"spinBox_Fc_grid_lines")
        self.spinBox_Fc_grid_lines.setMaximum(1000)
        self.spinBox_Fc_grid_lines.setValue(10)

        self.gridLayout_14.addWidget(self.spinBox_Fc_grid_lines, 5, 11, 1, 1)

        self.pushButton_refresh = QPushButton(self.tab_Argand)
        self.pushButton_refresh.setObjectName(u"pushButton_refresh")
        self.pushButton_refresh.setFont(font3)

        self.gridLayout_14.addWidget(self.pushButton_refresh, 3, 2, 1, 1)

        self.label_livePc = QLabel(self.tab_Argand)
        self.label_livePc.setObjectName(u"label_livePc")
        self.label_livePc.setAlignment(Qt.AlignCenter)

        self.gridLayout_14.addWidget(self.label_livePc, 2, 11, 1, 1)

        self.label_12 = QLabel(self.tab_Argand)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout_14.addWidget(self.label_12, 4, 10, 1, 1)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_14.addItem(self.horizontalSpacer_9, 2, 9, 1, 1)

        self.pushButton_Argand_Load = QPushButton(self.tab_Argand)
        self.pushButton_Argand_Load.setObjectName(u"pushButton_Argand_Load")

        self.gridLayout_14.addWidget(self.pushButton_Argand_Load, 2, 2, 1, 1)

        self.splitter = QSplitter(self.tab_Argand)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Horizontal)
        self.treeWidget_Argand_List = QTreeWidget(self.splitter)
        self.treeWidget_Argand_List.setObjectName(u"treeWidget_Argand_List")
        self.treeWidget_Argand_List.setEnabled(True)
        self.treeWidget_Argand_List.setEditTriggers(QAbstractItemView.DoubleClicked|QAbstractItemView.EditKeyPressed|QAbstractItemView.SelectedClicked)
        self.treeWidget_Argand_List.setDragEnabled(True)
        self.treeWidget_Argand_List.setDragDropMode(QAbstractItemView.DragDrop)
        self.treeWidget_Argand_List.setDefaultDropAction(Qt.MoveAction)
        self.treeWidget_Argand_List.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.treeWidget_Argand_List.setUniformRowHeights(True)
        self.treeWidget_Argand_List.setSortingEnabled(True)
        self.treeWidget_Argand_List.setColumnCount(0)
        self.splitter.addWidget(self.treeWidget_Argand_List)
        self.treeWidget_Argand_List.header().setCascadingSectionResizes(False)
        self.treeWidget_Argand_List.header().setMinimumSectionSize(50)
        self.treeWidget_Argand_List.header().setDefaultSectionSize(100)
        self.treeWidget_Argand_List.header().setHighlightSections(False)
        self.layoutWidget = QWidget(self.splitter)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.verticalLayout_argand = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_argand.setObjectName(u"verticalLayout_argand")
        self.verticalLayout_argand.setContentsMargins(0, 0, 0, 0)
        self.splitter.addWidget(self.layoutWidget)

        self.gridLayout_14.addWidget(self.splitter, 0, 0, 1, 12)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.checkBox_splitVector = QCheckBox(self.tab_Argand)
        self.checkBox_splitVector.setObjectName(u"checkBox_splitVector")
        self.checkBox_splitVector.setFont(font16)
        self.checkBox_splitVector.setLayoutDirection(Qt.LeftToRight)

        self.horizontalLayout_8.addWidget(self.checkBox_splitVector)

        self.checkBox_symmetricSplit = QCheckBox(self.tab_Argand)
        self.checkBox_symmetricSplit.setObjectName(u"checkBox_symmetricSplit")
        self.checkBox_symmetricSplit.setEnabled(False)
        self.checkBox_symmetricSplit.setLayoutDirection(Qt.LeftToRight)

        self.horizontalLayout_8.addWidget(self.checkBox_symmetricSplit)


        self.gridLayout_14.addLayout(self.horizontalLayout_8, 1, 5, 1, 3)

        self.checkBox_ArgandList_editable = QCheckBox(self.tab_Argand)
        self.checkBox_ArgandList_editable.setObjectName(u"checkBox_ArgandList_editable")

        self.gridLayout_14.addWidget(self.checkBox_ArgandList_editable, 5, 2, 1, 1)

        self.checkBox_SortOnOff = QCheckBox(self.tab_Argand)
        self.checkBox_SortOnOff.setObjectName(u"checkBox_SortOnOff")
        self.checkBox_SortOnOff.setChecked(True)

        self.gridLayout_14.addWidget(self.checkBox_SortOnOff, 4, 2, 1, 1)


        self.horizontalLayout.addLayout(self.gridLayout_14)

        self.tab_Main.addTab(self.tab_Argand, "")
        self.tab_AboutLicense = QWidget()
        self.tab_AboutLicense.setObjectName(u"tab_AboutLicense")
        self.horizontalLayout_81 = QHBoxLayout(self.tab_AboutLicense)
        self.horizontalLayout_81.setObjectName(u"horizontalLayout_81")
        self.toolBox = QToolBox(self.tab_AboutLicense)
        self.toolBox.setObjectName(u"toolBox")
        font17 = QFont()
        font17.setPointSize(12)
        font17.setItalic(True)
        font17.setUnderline(False)
        self.toolBox.setFont(font17)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.page_3.setGeometry(QRect(0, 0, 1192, 587))
        self.horizontalLayout_25 = QHBoxLayout(self.page_3)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_3)

        self.label_geometry = QLabel(self.page_3)
        self.label_geometry.setObjectName(u"label_geometry")

        self.horizontalLayout_25.addWidget(self.label_geometry)

        self.horizontalSpacer_14 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_14)

        self.toolBox.addItem(self.page_3, u"Geometry")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.page.setGeometry(QRect(0, 0, 1192, 587))
        self.verticalLayout_118 = QVBoxLayout(self.page)
        self.verticalLayout_118.setObjectName(u"verticalLayout_118")
        self.textEdit_aboutTxt = QTextEdit(self.page)
        self.textEdit_aboutTxt.setObjectName(u"textEdit_aboutTxt")
        self.textEdit_aboutTxt.setReadOnly(True)

        self.verticalLayout_118.addWidget(self.textEdit_aboutTxt)

        self.toolBox.addItem(self.page, u"About Torricelli")
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.page_2.setGeometry(QRect(0, 0, 98, 88))
        self.horizontalLayout_77 = QHBoxLayout(self.page_2)
        self.horizontalLayout_77.setObjectName(u"horizontalLayout_77")
        self.textEdit_licenseTxt = QTextEdit(self.page_2)
        self.textEdit_licenseTxt.setObjectName(u"textEdit_licenseTxt")
        self.textEdit_licenseTxt.setReadOnly(True)

        self.horizontalLayout_77.addWidget(self.textEdit_licenseTxt)

        self.toolBox.addItem(self.page_2, u"GPL General Public License")

        self.horizontalLayout_81.addWidget(self.toolBox)

        self.tab_Main.addTab(self.tab_AboutLicense, "")

        self.verticalLayout_131.addWidget(self.tab_Main)

        self.verticalLayout_131.setStretch(1, 10)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        font18 = QFont()
        font18.setFamilies([u"Ubuntu Mono"])
        self.statusbar.setFont(font18)
        MainWindow.setStatusBar(self.statusbar)
        QWidget.setTabOrder(self.pushButton_Argand_AddGroup, self.pushButton_Argand_Remove)
        QWidget.setTabOrder(self.pushButton_Argand_Remove, self.button_display_ey)
        QWidget.setTabOrder(self.button_display_ey, self.display_window)
        QWidget.setTabOrder(self.display_window, self.doubleSpinBox_ReflFit_sigma)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_sigma, self.doubleSpinBox_ReflDeviation_sigma)
        QWidget.setTabOrder(self.doubleSpinBox_ReflDeviation_sigma, self.doubleSpinBox_ReflFit_N)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_N, self.doubleSpinBox_ReflDeviation_N)
        QWidget.setTabOrder(self.doubleSpinBox_ReflDeviation_N, self.doubleSpinBox_ReflFit_dr)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_dr, self.doubleSpinBox_ReflDeviation_dr)
        QWidget.setTabOrder(self.doubleSpinBox_ReflDeviation_dr, self.doubleSpinBox_ReflFit_de)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_de, self.doubleSpinBox_ReflDeviation_de)
        QWidget.setTabOrder(self.doubleSpinBox_ReflDeviation_de, self.doubleSpinBox_ndp_EBragg)
        QWidget.setTabOrder(self.doubleSpinBox_ndp_EBragg, self.doubleSpinBox_ndp_delta_p)
        QWidget.setTabOrder(self.doubleSpinBox_ndp_delta_p, self.doubleSpinBox_ndp_delta_d)
        QWidget.setTabOrder(self.doubleSpinBox_ndp_delta_d, self.LineEdit_CurrentWorkingDirectory)
        QWidget.setTabOrder(self.LineEdit_CurrentWorkingDirectory, self.textEdit_licenseTxt)
        QWidget.setTabOrder(self.textEdit_licenseTxt, self.textEdit_aboutTxt)
        QWidget.setTabOrder(self.textEdit_aboutTxt, self.button_ey_file)
        QWidget.setTabOrder(self.button_ey_file, self.button_refl_file)
        QWidget.setTabOrder(self.button_refl_file, self.checkBox_ignore_hvCheck)
        QWidget.setTabOrder(self.checkBox_ignore_hvCheck, self.signal_name)
        QWidget.setTabOrder(self.signal_name, self.button_import)
        QWidget.setTabOrder(self.button_import, self.doubleSpinBox_ReflFit_InitVal_Norm)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_InitVal_Norm, self.doubleSpinBox_ReflFit_InitVal_Bgd)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_InitVal_Bgd, self.doubleSpinBox_ReflFit_InitVal_DeltaE)
        QWidget.setTabOrder(self.doubleSpinBox_ReflFit_InitVal_DeltaE, self.QTextEdit_FitResult_Refl)
        QWidget.setTabOrder(self.QTextEdit_FitResult_Refl, self.button_set_refl)
        QWidget.setTabOrder(self.button_set_refl, self.doubleSpinBox_EYFit_pc)
        QWidget.setTabOrder(self.doubleSpinBox_EYFit_pc, self.doubleSpinBox_stddev_ey_pc)
        QWidget.setTabOrder(self.doubleSpinBox_stddev_ey_pc, self.doubleSpinBox_EYFit_n)
        QWidget.setTabOrder(self.doubleSpinBox_EYFit_n, self.doubleSpinBox_n)
        QWidget.setTabOrder(self.doubleSpinBox_n, self.doubleSpinBox_fc)
        QWidget.setTabOrder(self.doubleSpinBox_fc, self.doubleSpinBox_stddev_n)
        QWidget.setTabOrder(self.doubleSpinBox_stddev_n, self.doubleSpinBox_EYFit_fc)
        QWidget.setTabOrder(self.doubleSpinBox_EYFit_fc, self.pushButton_exportGammaFile)
        QWidget.setTabOrder(self.pushButton_exportGammaFile, self.QTextEdit_FitResult_EY)
        QWidget.setTabOrder(self.QTextEdit_FitResult_EY, self.textEdit_gamma)
        QWidget.setTabOrder(self.textEdit_gamma, self.doubleSpinBox_pc)
        QWidget.setTabOrder(self.doubleSpinBox_pc, self.doubleSpinBox_stddev_ey_fc)
        QWidget.setTabOrder(self.doubleSpinBox_stddev_ey_fc, self.doubleSpinBox_ndp_Ekin)
        QWidget.setTabOrder(self.doubleSpinBox_ndp_Ekin, self.comboBox_NonDipolar_Element)
        QWidget.setTabOrder(self.comboBox_NonDipolar_Element, self.spinBox_NonDipolar_Element_Z)
        QWidget.setTabOrder(self.spinBox_NonDipolar_Element_Z, self.comboBox_NonDipolar_Shells)
        QWidget.setTabOrder(self.comboBox_NonDipolar_Shells, self.horizontalSlider_manual_fc)
        QWidget.setTabOrder(self.horizontalSlider_manual_fc, self.horizontalSlider_manual_pc)
        QWidget.setTabOrder(self.horizontalSlider_manual_pc, self.button_display_refl)
        QWidget.setTabOrder(self.button_display_refl, self.refl_name)
        QWidget.setTabOrder(self.refl_name, self.tab_Main)
        QWidget.setTabOrder(self.tab_Main, self.ey_name)
        QWidget.setTabOrder(self.ey_name, self.button_CurrentWorkingDirectory)

        self.retranslateUi(MainWindow)

        self.tab_Main.setCurrentIndex(5)
        self.toolBox.setCurrentIndex(1)
        self.toolBox.layout().setSpacing(6)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Torricelli", None))
        self.actionQuit.setText(QCoreApplication.translate("MainWindow", u"Close", None))
        self.label_39.setText(QCoreApplication.translate("MainWindow", u"Directory in which a single XSW data set is stored:", None))
        self.LineEdit_CurrentWorkingDirectory.setText(QCoreApplication.translate("MainWindow", u"/", None))
#if QT_CONFIG(tooltip)
        self.button_CurrentWorkingDirectory.setToolTip(QCoreApplication.translate("MainWindow", u"Find the folder", None))
#endif // QT_CONFIG(tooltip)
        self.button_CurrentWorkingDirectory.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.label_DCM_a.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"\u03b1 \u03b2 \u03b3 (\u00b0) =", None))
        self.label_FHbar_sample.setText("")
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"DW Temperature =", None))
        self.radioButton_Sample_Compound.setText(QCoreApplication.translate("MainWindow", u"&Compound", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>F<span style=\" font-weight:600; vertical-align:sub;\">H</span> =</p></body></html>", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Debye-Waller =</p><p>(B<span style=\" vertical-align:sub;\">n</span> in \u00c5\u00b2)</p></body></html>", None))
        self.label_FH_sample.setText("")
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Crystal system:", None))
        self.label_FHbar_DCM.setText("")
        self.label_Sample_Compound_Structure.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_DCM_Structure.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"c (\u00c5) =", None))
        self.pushButton_editDCM.setText(QCoreApplication.translate("MainWindow", u"Edit DCM", None))
        self.label_F0_DCM.setText("")
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"a (\u00c5) =", None))
        self.label_DCM_c.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Elemental_b.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_49.setText(QCoreApplication.translate("MainWindow", u"b (\u00c5) =", None))
        self.label_dhkl_DCM.setText("")
        self.doubleSpinBox_Sample_Compound_Temperature.setSuffix(QCoreApplication.translate("MainWindow", u" K", None))
        self.label_F0_sample.setText("")
        self.label_Compound_c.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_DCM_b.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>F<span style=\" font-weight:600; vertical-align:sub;\"><span style=\"text-decoration: overline\">H</span></span> =</p></body></html>", None))
        self.label_48.setText(QCoreApplication.translate("MainWindow", u"Bragg energy =", None))
        self.doubleSpinBox_Sample_Elemental_Temperature.setSuffix(QCoreApplication.translate("MainWindow", u" K", None))
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"DW method:", None))
        self.label_DW_sample_B.setText("")
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>F<span style=\" font-weight:600; vertical-align:sub;\">0</span> =</p></body></html>", None))
        self.label_EB_sample.setText("")
        self.label_Elemental_c.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Element:", None))
        self.radioButton_Sample_Elemental.setText(QCoreApplication.translate("MainWindow", u"&Elemental", None))
        self.label_Compound_a.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Compound_b.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_DW_sample_A.setText("")
        self.label_Elemental_a.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_CheckedValue.setText(QCoreApplication.translate("MainWindow", u"Checked values:", None))
        self.label_DCM_CheckedValue.setText(QCoreApplication.translate("MainWindow", u"No", None))
        self.label_Elemental_CheckedValue.setText(QCoreApplication.translate("MainWindow", u"No", None))
        self.label_Compound_CheckedValue.setText(QCoreApplication.translate("MainWindow", u"No", None))
        self.label_50.setText(QCoreApplication.translate("MainWindow", u"Substrate", None))
        self.label_Sample_Elemental_Structure.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.doubleSpinBox_DCM_Temperature.setSuffix(QCoreApplication.translate("MainWindow", u" K", None))
        self.label_FH_DCM.setText("")
        self.label_52.setText(QCoreApplication.translate("MainWindow", u"DCM", None))
        self.label_DW_sample.setText("")
        self.label_53.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>d<span style=\" vertical-align:sub;\">hkl</span> =</p></body></html>", None))
        self.label_dhkl_sample.setText("")
        self.label_DW_DCM_A.setText("")
        self.label_55.setText(QCoreApplication.translate("MainWindow", u"Type:", None))
        self.label_DCM_Type.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Sample_Elemental_Type.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Sample_Compound_Type.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Elemental_alpha.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Elemental_beta.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Elemental_gamma.setText(QCoreApplication.translate("MainWindow", u"--", None))
#if QT_CONFIG(tooltip)
        self.doubleSpinBox_sample_miscut.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.doubleSpinBox_sample_miscut.setPrefix(QCoreApplication.translate("MainWindow", u"\u03b6= ", None))
        self.doubleSpinBox_sample_miscut.setSuffix(QCoreApplication.translate("MainWindow", u"\u00b0", None))
#if QT_CONFIG(tooltip)
        self.doubleSpinBox_b_cr.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.doubleSpinBox_b_cr.setPrefix(QCoreApplication.translate("MainWindow", u"b= ", None))
#if QT_CONFIG(tooltip)
        self.doubleSpinBox_sample_deviation_NI.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.doubleSpinBox_sample_deviation_NI.setPrefix(QCoreApplication.translate("MainWindow", u"\u03be= ", None))
        self.doubleSpinBox_sample_deviation_NI.setSuffix(QCoreApplication.translate("MainWindow", u"\u00b0", None))
#if QT_CONFIG(tooltip)
        self.doubleSpinBox_theta.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.doubleSpinBox_theta.setPrefix(QCoreApplication.translate("MainWindow", u"\u03b8= ", None))
        self.doubleSpinBox_theta.setSuffix(QCoreApplication.translate("MainWindow", u" \u00b0", None))
        self.label_DCM_i.setText("")
        self.label_Compound_alpha.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Compound_beta.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Compound_gamma.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_Sample_Elemental_i.setText("")
        self.label_Sample_Compound_i.setText("")
        self.label_57.setText(QCoreApplication.translate("MainWindow", u"(hkil) =", None))
        self.label_DCM_alpha.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_DCM_beta.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.label_DCM_gamma.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.radioButton_sigma_pol_light.setText(QCoreApplication.translate("MainWindow", u"\u03c3-", None))
        self.radioButton_pi_pol_light.setText(QCoreApplication.translate("MainWindow", u"\u03c0-polarized light", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>P<span style=\" vertical-align:sub;\">Refl</span>=</p></body></html>", None))
        self.doubleSpinBox_sample_P_Refl.setPrefix("")
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>(\u03b6=0\u00b0, P<span style=\" vertical-align:sub;\">Refl</span>=1,</p></body></html>", None))
        self.doubleSpinBox_b_mo.setPrefix(QCoreApplication.translate("MainWindow", u"b= ", None))
        self.label_51.setText(QCoreApplication.translate("MainWindow", u")", None))
        self.pushButton_calculateAllStructureFactors.setText(QCoreApplication.translate("MainWindow", u"Structure &factors,\n"
"reflectivity and phase", None))
        self.label_theoReflRange.setText(QCoreApplication.translate("MainWindow", u"Photon energy range:", None))
        self.doubleSpinBox_theoReflRange.setPrefix(QCoreApplication.translate("MainWindow", u"\u00b1 ", None))
        self.doubleSpinBox_theoReflRange.setSuffix(QCoreApplication.translate("MainWindow", u" eV", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"(\u03c3-polarized light)", None))
        self.tab_Main.setTabText(self.tab_Main.indexOf(self.tab_Ideal_Refl), QCoreApplication.translate("MainWindow", u"Theoretical reflectivity and phase", None))
#if QT_CONFIG(tooltip)
        self.checkBox_AngularModeToggle.setToolTip("")
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(statustip)
        self.checkBox_AngularModeToggle.setStatusTip("")
#endif // QT_CONFIG(statustip)
        self.checkBox_AngularModeToggle.setText(QCoreApplication.translate("MainWindow", u"Angular mode", None))
        self.button_display_refl.setText(QCoreApplication.translate("MainWindow", u"Display", None))
#if QT_CONFIG(tooltip)
        self.button_refl_file.setToolTip(QCoreApplication.translate("MainWindow", u"Find the file", None))
#endif // QT_CONFIG(tooltip)
        self.button_refl_file.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.checkBox_ignore_hvCheck.setText(QCoreApplication.translate("MainWindow", u"Ignore the match between Yield and Reflectivity", None))
        self.button_import.setText(QCoreApplication.translate("MainWindow", u"Import re&flectivity and yield", None))
        self.button_display_ey.setText(QCoreApplication.translate("MainWindow", u"&Display", None))
#if QT_CONFIG(tooltip)
        self.button_ey_file.setToolTip(QCoreApplication.translate("MainWindow", u"Find the file", None))
#endif // QT_CONFIG(tooltip)
        self.button_ey_file.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Reflectivity and I<span style=\" vertical-align:sub;\">0</span>:</p></body></html>", None))
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"Yield:", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Selected components {i}:", None))
        self.label_signal.setText(QCoreApplication.translate("MainWindow", u"Components to sum:", None))
        self.column_name_label.setText("")
        self.button_angles_file.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.button_display_angles.setText(QCoreApplication.translate("MainWindow", u"Display", None))
        self.label_angles.setText(QCoreApplication.translate("MainWindow", u"Angles:", None))
        self.label_select_slice.setText(QCoreApplication.translate("MainWindow", u"Select slice:", None))
#if QT_CONFIG(tooltip)
        self.spinBox_SelectedSlice.setToolTip(QCoreApplication.translate("MainWindow", u"Select the slice you want to analize in the further tabs.", None))
#endif // QT_CONFIG(tooltip)
        self.spinBox_SelectedSlice.setSuffix("")
        self.spinBox_SelectedSlice.setPrefix(QCoreApplication.translate("MainWindow", u"j = ", None))
        self.label_sliceAngle.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>=&gt; \u03c6<span style=\" vertical-align:super;\">e</span><span style=\" vertical-align:sub;\">j</span> = </p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.label_AngleOfSlice.setToolTip(QCoreApplication.translate("MainWindow", u"Angle that corresponds to you chosen slice. This is calculated from the angle range you have selected in MCP Angles.", None))
#endif // QT_CONFIG(tooltip)
        self.label_AngleOfSlice.setText(QCoreApplication.translate("MainWindow", u"--\u00b0", None))
        self.label_angles_file_info.setText(QCoreApplication.translate("MainWindow", u">import refl and yield data first<", None))
        self.tab_Main.setTabText(self.tab_Main.indexOf(self.tab_Import), QCoreApplication.translate("MainWindow", u"Import experimental data", None))
        self.label_Norm_fit.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>N<span style=\" vertical-align:sub;\">R</span> = </p></body></html>", None))
        self.label_pm_1.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_pm_2.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_DR_fit.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>R<span style=\" vertical-align:sub;\">0</span> = </p></body></html>", None))
        self.label_pm_3.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_DE_fit.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>\u03b4h\u03bd =</p></body></html>", None))
        self.label_pm_4.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Initial values", None))
#if QT_CONFIG(tooltip)
        self.QTextEdit_FitResult_Refl.setToolTip(QCoreApplication.translate("MainWindow", u"Reflectivity fit log", None))
#endif // QT_CONFIG(tooltip)
        self.label_refl_chi.setText("")
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_refl_RSquared.setText(QCoreApplication.translate("MainWindow", u"R\u00b2", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_sigma_fit.setText(QCoreApplication.translate("MainWindow", u"\u03c3 = ", None))
        self.doubleSpinBox_ReflFit_InitVal_Sigma.setSuffix(QCoreApplication.translate("MainWindow", u" eV", None))
        self.button_set_refl.setText(QCoreApplication.translate("MainWindow", u"&Reset", None))
        self.doubleSpinBox_ReflFit_InitVal_DeltaE.setSuffix(QCoreApplication.translate("MainWindow", u" eV", None))
        self.label_estimate_3.setText(QCoreApplication.translate("MainWindow", u"Fit result \u00b1 standard deviation", None))
        self.button_fit_refl.setText(QCoreApplication.translate("MainWindow", u"&Fit reflectivity", None))
        self.label_54.setText(QCoreApplication.translate("MainWindow", u"(\u03c3 = 0 eV)", None))
        self.tab_Main.setTabText(self.tab_Main.indexOf(self.tab_Fit_Refl), QCoreApplication.translate("MainWindow", u"Fit reflectivity", None))
        self.label_pol.setText(QCoreApplication.translate("MainWindow", u"?-polarization", None))
        self.label_theta_p_2.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>\u03c6<span style=\" vertical-align:super;\">e</span><span style=\" vertical-align:sub;\">j</span> = </p></body></html>", None))
        self.doubleSpinBox_ndp_phi.setSuffix(QCoreApplication.translate("MainWindow", u" \u00b0", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>P=</p></body></html>", None))
        self.checkBox_ignore_MonteCarlo.setText(QCoreApplication.translate("MainWindow", u"Ignore Monte Carlo analysis", None))
        self.label_pm_7.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_estimate_2.setText(QCoreApplication.translate("MainWindow", u"Fit result \u00b1 statistical errors", None))
        self.checkBox_eyfit_fitgamma.setText("")
        self.label_gamma.setText(QCoreApplication.translate("MainWindow", u"Fit \u03b3=", None))
        self.checkBox_eyfit_fitN.setText("")
        self.label_37.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Fit N<span style=\" vertical-align:sub;\">Y</span>=</p></body></html>", None))
        self.pushButton_reset_initial_parameters.setText(QCoreApplication.translate("MainWindow", u"&Reset", None))
        self.label_ey_RSquared.setText(QCoreApplication.translate("MainWindow", u"R\u00b2", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_fit_ey_chi.setText("")
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.checkBox_display_manual_EY.setText(QCoreApplication.translate("MainWindow", u"Show initial values curve (red):", None))
        self.label_initialChiSquared.setText("")
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\">\u00b1</p></body></html>", None))
        self.label_pm_9.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.checkBox_eyfit_fitSr.setText("")
        self.label_sr.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Fit S<span style=\" vertical-align:sub;\">R</span>=</p></body></html>", None))
        self.button_fit_ey.setText(QCoreApplication.translate("MainWindow", u"&Fit yield", None))
        self.label_pm_10.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"Tabulated \u03b3:", None))
        self.pushButton_exportGammaFile.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"Yield fit log:", None))
        self.radioButton_EYinit_theo_gamma.setText(QCoreApplication.translate("MainWindow", u"Theo.", None))
        self.radioButton_EYinit_man_gamma.setText(QCoreApplication.translate("MainWindow", u"Man.", None))
        self.label_pm_8.setText(QCoreApplication.translate("MainWindow", u"\u00b1", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Initial values", None))
        self.pushButton_saveToArgand.setText(QCoreApplication.translate("MainWindow", u"&Save and plot\n"
"in Argand", None))
        self.pushButton_set_fitParam_for_manual.setText(QCoreApplication.translate("MainWindow", u"Fit results as\n"
"initial values", None))
        self.label_sr_from_gamma.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>S<span style=\" vertical-align:sub;\">R</span>=</p></body></html>", None))
        self.label_si.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>|S<span style=\" vertical-align:sub;\">I</span>| = </p></body></html>", None))
        self.label_psi.setText(QCoreApplication.translate("MainWindow", u"\u03a8 = ", None))
        self.label_Q0.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Q<span style=\" font-weight:600; vertical-align:sub;\">0</span>=</p></body></html>", None))
        self.label_QH.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Q<span style=\" font-weight:600; vertical-align:sub;\">H</span>=</p></body></html>", None))
        self.label_sr_from_gamma_fitResult.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>S<span style=\" vertical-align:sub;\">R</span>=</p></body></html>", None))
        self.label_si_fitResult.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>|S<span style=\" vertical-align:sub;\">I</span>| = </p></body></html>", None))
        self.label_psi_fitResult.setText(QCoreApplication.translate("MainWindow", u"\u03a8 = ", None))
        self.label_Q0_fitResult.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Q<span style=\" font-weight:600; vertical-align:sub;\">0</span>=</p></body></html>", None))
        self.label_QH_fitResult.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Q<span style=\" font-weight:600; vertical-align:sub;\">H</span>=</p></body></html>", None))
        self.radioButton_EYinit_man_SR.setText(QCoreApplication.translate("MainWindow", u"Man.", None))
        self.checkBox_eyfit_fitPc.setText("")
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Fit P<span style=\" vertical-align:sub;\">c</span>=</p></body></html>", None))
        self.checkBox_eyfit_fitFc.setText("")
        self.label_46.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Fit F<span style=\" vertical-align:sub;\">c</span>=</p></body></html>", None))
        self.doubleSpinBox_ndp_delta_p.setPrefix(QCoreApplication.translate("MainWindow", u"\u03b4p = ", None))
        self.doubleSpinBox_ndp_delta_d.setPrefix(QCoreApplication.translate("MainWindow", u"\u03b4d = ", None))
        self.label_delta.setText(QCoreApplication.translate("MainWindow", u"\u0394 = ", None))
        self.label_E_Bragg_2.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>E<span style=\" vertical-align:sub;\">Bragg</span>=</p></body></html>", None))
        self.doubleSpinBox_ndp_EBragg.setSuffix(QCoreApplication.translate("MainWindow", u" eV", None))
        self.label_E_Kin_2.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>E<span style=\" vertical-align:sub;\">Kin</span>=</p></body></html>", None))
        self.doubleSpinBox_ndp_Ekin.setSuffix(QCoreApplication.translate("MainWindow", u" eV", None))
        self.radioButton_DQ_approx.setText(QCoreApplication.translate("MainWindow", u"Dipole + Quadrupole approximation", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Element:", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Z =", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Subshell:", None))
#if QT_CONFIG(tooltip)
        self.comboBox_NonDipolar_Shells.setToolTip(QCoreApplication.translate("MainWindow", u"IMPORTANT: Non-dipolar parameter theory only valid for s-subshells!", None))
#endif // QT_CONFIG(tooltip)
        self.label_34.setText(QCoreApplication.translate("MainWindow", u"(only s is defined)", None))
        self.radioButton_D_approx.setText(QCoreApplication.translate("MainWindow", u"Dipole approximation (\u03b3=0)", None))
        self.tab_Main.setTabText(self.tab_Main.indexOf(self.tab_Fit_EY), QCoreApplication.translate("MainWindow", u"Fit photoelectron yield", None))
        self.label_ArgandVersion.setText("")
        self.pushButton_Argand_Remove.setText(QCoreApplication.translate("MainWindow", u"Remove", None))
        self.checkBox_Argand_display_group_errorBars.setText(QCoreApplication.translate("MainWindow", u"Show gp error bars", None))
        self.pushButton_Argand_AddGroup.setText(QCoreApplication.translate("MainWindow", u"&Add group", None))
        self.checkBox_Argand_display_originVectors.setText(QCoreApplication.translate("MainWindow", u"Show gp vect.", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"A", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Fc =</p></body></html>", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"B", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Pc =</p></body></html>", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"n =", None))
        self.checkBox_Argand_display_errorBars.setText(QCoreApplication.translate("MainWindow", u"Show all error bars", None))
#if QT_CONFIG(tooltip)
        self.checkBox_displayLabels.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.checkBox_displayLabels.setText(QCoreApplication.translate("MainWindow", u"Show labels", None))
#if QT_CONFIG(tooltip)
        self.pushButton_GpBySlice.setToolTip(QCoreApplication.translate("MainWindow", u"This will regroup all the items from the selected groups. Grouping them by slice.", None))
#endif // QT_CONFIG(tooltip)
        self.pushButton_GpBySlice.setText(QCoreApplication.translate("MainWindow", u"Group by slice", None))
        self.pushButton_Argand_removeAll.setText(QCoreApplication.translate("MainWindow", u"Remove all", None))
        self.pushButton_Argand_ManualValues.setText(QCoreApplication.translate("MainWindow", u"Add point &manually", None))
        self.pushButton_Argand_AddDataset.setText(QCoreApplication.translate("MainWindow", u"Add &point from file", None))
        self.label_liveFc.setText(QCoreApplication.translate("MainWindow", u"N/A", None))
        self.pushButton_Argand_Save.setText(QCoreApplication.translate("MainWindow", u"&Save", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Nr. of Fc grid lines", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"Cursor", None))
        self.pushButton_refresh.setText(QCoreApplication.translate("MainWindow", u"Refresh", None))
        self.label_livePc.setText(QCoreApplication.translate("MainWindow", u"N/A", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Nr. of Pc grid lines", None))
        self.pushButton_Argand_Load.setText(QCoreApplication.translate("MainWindow", u"&Load", None))
        self.checkBox_splitVector.setText(QCoreApplication.translate("MainWindow", u"Split", None))
#if QT_CONFIG(tooltip)
        self.checkBox_symmetricSplit.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.checkBox_symmetricSplit.setText(QCoreApplication.translate("MainWindow", u"symmetrize", None))
        self.checkBox_ArgandList_editable.setText(QCoreApplication.translate("MainWindow", u"Editable list", None))
        self.checkBox_SortOnOff.setText(QCoreApplication.translate("MainWindow", u"Sortable list", None))
        self.tab_Main.setTabText(self.tab_Main.indexOf(self.tab_Argand), QCoreApplication.translate("MainWindow", u"Argand diagram", None))
        self.label_geometry.setText(QCoreApplication.translate("MainWindow", u"Geometry image", None))
        self.toolBox.setItemText(self.toolBox.indexOf(self.page_3), QCoreApplication.translate("MainWindow", u"Geometry", None))
        self.textEdit_aboutTxt.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'Noto Sans'; font-size:12pt; font-weight:400; font-style:italic;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">Torricelli is a software to analyze XSW (X-ray Standing Wave) data</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Sans Serif'; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    Copyright </"
                        "span><span style=\" font-family:'Sans Serif'; font-style:normal;\">\u00a9</span><span style=\" font-family:'Courier New,courier'; font-style:normal;\"> 2010-2013  Giuseppe Mercurio</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    Copyright </span><span style=\" font-family:'Sans Serif'; font-style:normal;\">\u00a9</span><span style=\" font-family:'Courier New,courier'; font-style:normal;\"> 2013-2020  Fran\u00e7ois C. Bocquet</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    Copyright </span><span style=\" font-family:'Sans Serif'; font-style:normal;\">\u00a9</span><span style=\" font-family:'Courier New,courier'; font-style:normal;\"> 2014-2018  Markus Franke</span></p>\n"
"<p style=\" margin"
                        "-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    Copyright </span><span style=\" font-family:'Sans Serif'; font-style:normal;\">\u00a9</span><span style=\" font-family:'Courier New,courier'; font-style:normal;\"> 2019       Xiaosheng Yang</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    Torricelli is free software: you can redistribute it and/or modify</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'"
                        "Courier New,courier'; font-style:normal;\">    it under the terms of the GNU General Public License as published by</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    the Free Software Foundation, either version 3 of the License, or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    any later version.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; f"
                        "ont-style:normal;\">    Torricelli is distributed in the hope that it will be useful,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    but WITHOUT ANY WARRANTY; without even the implied warranty of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    GNU General Public License for more details.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-inde"
                        "nt:0; text-indent:0px; font-family:'Courier New,courier'; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    You should have received a copy of the GNU General Public License</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">    along with this program (see below).  If not, see &lt;http://www.gnu.org/licenses/&gt;.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">Contact Information:<br />Peter Gr\u00fcnberg Institut (PGI-3)<br />Forschungszentrum Juelich GmbH<br />Leo Brandt Strasse, 52425 Juelich, Germany<br />www.fz-ju"
                        "elich.de</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">Tel.: +49 2461 61-3987<br />Fax.: +49 2461 61-3907</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-style:normal;\">Email:<br />giuseppe.mercurio@desy.de<br />f.bocquet@fz-juelich.de</span></p></body></html>", None))
        self.toolBox.setItemText(self.toolBox.indexOf(self.page), QCoreApplication.translate("MainWindow", u"About Torricelli", None))
        self.textEdit_licenseTxt.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'Noto Sans'; font-size:12pt; font-weight:400; font-style:italic;\">\n"
"<p style=\" margin-top:0px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">                     GNU GENERAL PUBLIC LICENSE</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">                       Version 3, 29 June 2007</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; fo"
                        "nt-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"> Copyright (C) 2007 Free Software Foundation, Inc. &lt;http://fsf.org/&gt;</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"> Everyone is permitted to copy and distribute verbatim copies</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"> of this license document, but changing it is not allowed.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; mar"
                        "gin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">                            Preamble</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The GNU General Public License is a free, copyleft license for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-bloc"
                        "k-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">software and other kinds of works.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The licenses for most software and other practical works are designed</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to take away your freedom to share and change the works.  By contrast,</span></p>\n"
"<p style=\" margin-top:0px; margin-bo"
                        "ttom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the GNU General Public License is intended to guarantee your freedom to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">share and change all versions of a program--to make sure it remains free</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">software for all its users.  We, the Free Software Foundation, use the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-s"
                        "ize:10pt; font-style:normal;\">GNU General Public License for most of our software; it applies also to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">any other work released this way by its authors.  You can apply it to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">your programs, too.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font"
                        "-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  When we speak of free software, we are referring to freedom, not</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">price.  Our General Public Licenses are designed to make sure that you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">have the freedom to distribute copies of free software (and charge for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">them if you wish), that you receive source code or can get it if you</span></p>"
                        "\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">want it, that you can change the software or use pieces of it in new</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">free programs, and that you know you can do these things.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  To pro"
                        "tect your rights, we need to prevent others from denying you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">these rights or asking you to surrender the rights.  Therefore, you have</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">certain responsibilities if you distribute copies of the software, or if</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">you modify it: responsibilities to respect the freedom of others.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0"
                        "px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  For example, if you distribute copies of such a program, whether</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">gratis or for a fee, you must pass on to the recipients the same</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">freedoms that you received.  You must make sure that they, too, receive</spa"
                        "n></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">or can get the source code.  And you must show them these terms so they</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">know their rights.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Developers that use the GNU GPL prot"
                        "ect your rights with two steps:</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">(1) assert copyright on the software, and (2) offer you this License</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">giving you legal permission to copy, distribute and/or modify it.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,couri"
                        "er'; font-size:10pt; font-style:normal;\">  For the developers' and authors' protection, the GPL clearly explains</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">that there is no warranty for this free software.  For both users' and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">authors' sake, the GPL requires that modified versions be marked as</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">changed, so that their problems will not be attributed erroneously to</span></p>\n"
"<p style=\" margin"
                        "-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">authors of previous versions.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Some devices are designed to deny users access to install or run</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modified versions of the software inside them, although the m"
                        "anufacturer</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">can do so.  This is fundamentally incompatible with the aim of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">protecting users' freedom to change the software.  The systematic</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">pattern of such abuse occurs in the area of products for individuals to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span s"
                        "tyle=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">use, which is precisely where it is most unacceptable.  Therefore, we</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">have designed this version of the GPL to prohibit the practice for those</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">products.  If such problems arise substantially in other domains, we</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">stand ready to extend this provision to those domains in future "
                        "versions</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">of the GPL, as needed to protect the freedom of users.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Finally, every program is threatened constantly by software patents.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:"
                        "normal;\">States should not allow patents to restrict development and use of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">software on general-purpose computers, but in those that do, we wish to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">avoid the special danger that patents applied to a free program could</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">make it effectively proprietary.  To prevent this, the GPL assures that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; mar"
                        "gin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">patents cannot be used to render the program non-free.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The precise terms and conditions for copying, distribution and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modification follow.</span></p>\n"
"<p style=\"-qt-paragraph-type:empt"
                        "y; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">                       TERMS AND CONDITIONS</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  0. Definitions.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; "
                        "margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  &quot;This License&quot; refers to version 3 of the GNU General Public License.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  &quot;Copyright&quot; also means copyright-like laws that apply to other kinds of</span></p>\n"
"<p style=\" margin-top:0px; margin-botto"
                        "m:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">works, such as semiconductor masks.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  &quot;The Program&quot; refers to any copyrightable work licensed under this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">License.  Each licensee is addressed as &quot;you&quot;.  &quot;L"
                        "icensees&quot; and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">&quot;recipients&quot; may be individuals or organizations.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  To &quot;modify&quot; a work means to copy from or adapt all or part of the work</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; "
                        "font-size:10pt; font-style:normal;\">in a fashion requiring copyright permission, other than the making of an</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">exact copy.  The resulting work is called a &quot;modified version&quot; of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">earlier work or a work &quot;based on&quot; the earlier work.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px;"
                        " -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A &quot;covered work&quot; means either the unmodified Program or a work based</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">on the Program.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  To &quot;propagate&quot; a work means to do anything with it that, without</span></p>\n"
"<p style=\" margin-top:0px; marg"
                        "in-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">permission, would make you directly or secondarily liable for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">infringement under applicable copyright law, except executing it on a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">computer or modifying a private copy.  Propagation includes copying,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; "
                        "font-style:normal;\">distribution (with or without modification), making available to the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">public, and in some countries other activities as well.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  To &quot;convey&quot; a work means any kind of propagation that enables other</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-"
                        "indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">parties to make or receive copies.  Mere interaction with a user through</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">a computer network, with no transfer of a copy, is not conveying.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  An interactive user interface displays &quot;Appropriate Legal Notices&quot;</span></p>\n"
"<p style=\" ma"
                        "rgin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to the extent that it includes a convenient and prominently visible</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">feature that (1) displays an appropriate copyright notice, and (2)</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">tells the user that there is no warranty for the work (except to the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,couri"
                        "er'; font-size:10pt; font-style:normal;\">extent that warranties are provided), that licensees may convey the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">work under this License, and how to view a copy of this License.  If</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the interface presents a list of user commands or options, such as a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">menu, a prominent item in the list meets this criterion.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty;"
                        " margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  1. Source Code.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The &quot;source code&quot; for a work means the preferred form of the work</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-lef"
                        "t:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">for making modifications to it.  &quot;Object code&quot; means any non-source</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">form of a work.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A &quot;Standard Interface&quot; means an interface that either is an official</span></p>\n"
"<p styl"
                        "e=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">standard defined by a recognized standards body, or, in the case of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">interfaces specified for a particular programming language, one that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">is widely used among developers working in that language.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New"
                        ",courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The &quot;System Libraries&quot; of an executable work include anything, other</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">than the work as a whole, that (a) is included in the normal form of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">packaging a Major Component, but which is not part of that Major</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0"
                        "px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Component, and (b) serves only to enable use of the work with that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Major Component, or to implement a Standard Interface for which an</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">implementation is available to the public in source code form.  A</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">&quot;Major Component&quot"
                        ";, in this context, means a major essential component</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">(kernel, window system, and so on) of the specific operating system</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">(if any) on which the executable work runs, or a compiler used to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">produce the work, or an object code interpreter used to run it.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; "
                        "margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The &quot;Corresponding Source&quot; for a work in object code form means all</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the source code needed to generate, install, and (for an executable</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">work) run the object code and to modify the work, including scripts to</span></p>"
                        "\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">control those activities.  However, it does not include the work's</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">System Libraries, or general-purpose tools or generally available free</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">programs which are used unmodified in performing those activities but</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-fa"
                        "mily:'Courier New,courier'; font-size:10pt; font-style:normal;\">which are not part of the work.  For example, Corresponding Source</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">includes interface definition files associated with source files for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the work, and the source code for shared libraries and dynamically</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">linked subprograms that the work is specifically designed to require,</span></p>\n"
"<p "
                        "style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">such as by intimate data communication or control flow between those</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">subprograms and other parts of the work.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The Corresponding Source need n"
                        "ot include anything that users</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">can regenerate automatically from other parts of the Corresponding</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Source.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The Corresponding"
                        " Source for a work in source code form is that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">same work.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  2. Basic Permissions.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-t"
                        "op:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  All rights granted under this License are granted for the term of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">copyright on the Program, and are irrevocable provided the stated</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">conditions are met.  This License explicitly affirms your unlimited</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; fon"
                        "t-size:10pt; font-style:normal;\">permission to run the unmodified Program.  The output from running a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">covered work is covered by this License only if the output, given its</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">content, constitutes a covered work.  This License acknowledges your</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">rights of fair use or other equivalent, as provided by copyright law.</span></p>\n"
"<p style=\"-qt-paragraph-type"
                        ":empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may make, run and propagate covered works that you do not</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">convey, without conditions so long as your license otherwise remains</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in force.  You may convey covered wo"
                        "rks to others for the sole purpose</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">of having them make modifications exclusively for you, or provide you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">with facilities for running those works, provided that you comply with</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the terms of this License in conveying all material for which you do</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-inde"
                        "nt:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">not control copyright.  Those thus making or running the covered works</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">for you must do so exclusively on your behalf, under your direction</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">and control, on terms that prohibit them from making any copies of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">your copyrighted material outside thei"
                        "r relationship with you.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Conveying under any other circumstances is permitted solely under</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the conditions stated below.  Sublicensing is not allowed; section 10</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier';"
                        " font-size:10pt; font-style:normal;\">makes it unnecessary.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  3. Protecting Users' Legal Rights From Anti-Circumvention Law.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:no"
                        "rmal;\">  No covered work shall be deemed part of an effective technological</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">measure under any applicable law fulfilling obligations under article</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">11 of the WIPO copyright treaty adopted on 20 December 1996, or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">similar laws prohibiting or restricting circumvention of such</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; marg"
                        "in-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">measures.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  When you convey a covered work, you waive any legal power to forbid</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">circumvention of technological measures to the extent such circumvention</span></p>\n"
"<p style=\" margin-top:0px; margin-botto"
                        "m:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">is effected by exercising rights under this License with respect to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the covered work, and you disclaim any intention to limit operation or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modification of the work as a means of enforcing, against the work's</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; f"
                        "ont-style:normal;\">users, your or third parties' legal rights to forbid circumvention of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">technological measures.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  4. Conveying Verbatim Copies.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-siz"
                        "e:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may convey verbatim copies of the Program's source code as you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">receive it, in any medium, provided that you conspicuously and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">appropriately publish on each copy an appropriate copyright notice;</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-inden"
                        "t:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">keep intact all notices stating that this License and any</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">non-permissive terms added in accord with section 7 apply to the code;</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">keep intact all notices of the absence of any warranty; and give all</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">recipients a copy of this License along with the Program.</spa"
                        "n></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may charge any price or no price for each copy that you convey,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">and you may offer support or warranty protection for a fee.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:n"
                        "ormal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  5. Conveying Modified Source Versions.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may convey a work based on the Program, or the modifications to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">produ"
                        "ce it from the Program, in the form of source code under the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">terms of section 4, provided that you also meet all of these conditions:</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    a) The work must carry prominent notices stating that you modified</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span s"
                        "tyle=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    it, and giving a relevant date.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    b) The work must carry prominent notices stating that it is</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    released under this License and any conditions added under section</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; "
                        "-qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    7.  This requirement modifies the requirement in section 4 to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    &quot;keep intact all notices&quot;.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    c) You must license the entire work, as a whole, under this</span></p>\n"
"<p style=\" margin-top:0px; margin-b"
                        "ottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    License to anyone who comes into possession of a copy.  This</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    License will therefore apply, along with any applicable section 7</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    additional terms, to the whole of the work, and all its parts,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; fon"
                        "t-style:normal;\">    regardless of how they are packaged.  This License gives no</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    permission to license the work in any other way, but it does not</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    invalidate such permission if you have separately received it.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0"
                        "px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    d) If the work has interactive user interfaces, each must display</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Appropriate Legal Notices; however, if the Program has interactive</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    interfaces that do not display Appropriate Legal Notices, your</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    work need not make them do so.</span></p>\n"
"<p st"
                        "yle=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A compilation of a covered work with other separate and independent</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">works, which are not by their nature extensions of the covered work,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">and wh"
                        "ich are not combined with it such as to form a larger program,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in or on a volume of a storage or distribution medium, is called an</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">&quot;aggregate&quot; if the compilation and its resulting copyright are not</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">used to limit the access or legal rights of the compilation's users</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; m"
                        "argin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">beyond what the individual works permit.  Inclusion of a covered work</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in an aggregate does not cause this License to apply to the other</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">parts of the aggregate.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; ma"
                        "rgin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  6. Conveying Non-Source Forms.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may convey a covered work in object code form under the terms</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">of sections 4 and 5, provided that you also convey the</span></p>\n"
""
                        "<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">machine-readable Corresponding Source under the terms of this License,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in one of these ways:</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    a) Convey the object code in, or embodied i"
                        "n, a physical product</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    (including a physical distribution medium), accompanied by the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Corresponding Source fixed on a durable physical medium</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    customarily used for software interchange.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; f"
                        "ont-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    b) Convey the object code in, or embodied in, a physical product</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    (including a physical distribution medium), accompanied by a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    written offer, valid for at least three years and valid for as</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margi"
                        "n-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    long as you offer spare parts or customer support for that product</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    model, to give anyone who possesses the object code either (1) a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    copy of the Corresponding Source for all the software in the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    product "
                        "that is covered by this License, on a durable physical</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    medium customarily used for software interchange, for a price no</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    more than your reasonable cost of physically performing this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    conveying of source, or (2) access to copy the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0;"
                        " text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Corresponding Source from a network server at no charge.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    c) Convey individual copies of the object code with a copy of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    written offer to provide the Corresponding Source.  This</span></p>\n"
"<p style=\" margin-top:0px; margin"
                        "-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    alternative is allowed only occasionally and noncommercially, and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    only if you received the object code with such an offer, in accord</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    with subsection 6b.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p"
                        ">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    d) Convey the object code by offering access from a designated</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    place (gratis or for a charge), and offer equivalent access to the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Corresponding Source in the same way through the same place at no</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-f"
                        "amily:'Courier New,courier'; font-size:10pt; font-style:normal;\">    further charge.  You need not require recipients to copy the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Corresponding Source along with the object code.  If the place to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    copy the object code is a network server, the Corresponding Source</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    may be on a different server (operated by you or a third party)</span></p>\n"
"<"
                        "p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    that supports equivalent copying facilities, provided you maintain</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    clear directions next to the object code saying where to find the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Corresponding Source.  Regardless of what server hosts the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Cour"
                        "ier New,courier'; font-size:10pt; font-style:normal;\">    Corresponding Source, you remain obligated to ensure that it is</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    available for as long as needed to satisfy these requirements.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    e) Convey the object code using peer-to-peer transmission, provided</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-"
                        "right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    you inform other peers where the object code and Corresponding</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Source of the work are being offered to the general public at no</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    charge under subsection 6d.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; "
                        "margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A separable portion of the object code, whose source code is excluded</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">from the Corresponding Source as a System Library, need not be</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">included in conveying the object code work.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style"
                        ":normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A &quot;User Product&quot; is either (1) a &quot;consumer product&quot;, which means any</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">tangible personal property which is normally used for personal, family,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">or household purposes, or (2) anything designed or sold for incorporation</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-i"
                        "ndent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">into a dwelling.  In determining whether a product is a consumer product,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">doubtful cases shall be resolved in favor of coverage.  For a particular</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">product received by a particular user, &quot;normally used&quot; refers to a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">typical or common"
                        " use of that class of product, regardless of the status</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">of the particular user or of the way in which the particular user</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">actually uses, or expects or is expected to use, the product.  A product</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">is a consumer product regardless of whether the product has substantial</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-rig"
                        "ht:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">commercial, industrial or non-consumer uses, unless such uses represent</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the only significant mode of use of the product.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  &quot;Installation Information&quot; for a User Product means any methods,</span></p>\n"
"<"
                        "p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">procedures, authorization keys, or other information required to install</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">and execute modified versions of a covered work in that User Product from</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">a modified version of its Corresponding Source.  The information must</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font"
                        "-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">suffice to ensure that the continued functioning of the modified object</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">code is in no case prevented or interfered with solely because</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modification has been made.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; "
                        "text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  If you convey an object code work under this section in, or with, or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">specifically for use in, a User Product, and the conveying occurs as</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">part of a transaction in which the right of possession and use of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">User Product is transferred to the recip"
                        "ient in perpetuity or for a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">fixed term (regardless of how the transaction is characterized), the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Corresponding Source conveyed under this section must be accompanied</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">by the Installation Information.  But this requirement does not apply</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; tex"
                        "t-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">if neither you nor any third party retains the ability to install</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modified object code on the User Product (for example, the work has</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">been installed in ROM).</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-r"
                        "ight:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The requirement to provide Installation Information does not include a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">requirement to continue to provide support service, warranty, or updates</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">for a work that has been modified or installed by the recipient, or for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">th"
                        "e User Product in which it has been modified or installed.  Access to a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">network may be denied when the modification itself materially and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">adversely affects the operation of the network or violates the rules and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">protocols for communication across the network.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-lef"
                        "t:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Corresponding Source conveyed, and Installation Information provided,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in accord with this section must be in a format that is publicly</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">documented (and with an implementation available to the public in</span></p>\n"
"<p s"
                        "tyle=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">source code form), and must require no special password or key for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">unpacking, reading or copying.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  7. Additional Terms.</span></p>\n"
"<p style"
                        "=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  &quot;Additional permissions&quot; are terms that supplement the terms of this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">License by making exceptions from one or more of its conditions.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Ad"
                        "ditional permissions that are applicable to the entire Program shall</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">be treated as though they were included in this License, to the extent</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">that they are valid under applicable law.  If additional permissions</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">apply only to part of the Program, that part may be used separately</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; "
                        "margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">under those permissions, but the entire Program remains governed by</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">this License without regard to the additional permissions.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  When you convey a copy of a covered work, you may at your option</span></p>"
                        "\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">remove any additional permissions from that copy, or from any part of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">it.  (Additional permissions may be written to require their own</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">removal in certain cases when you modify the work.)  You may place</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'"
                        "Courier New,courier'; font-size:10pt; font-style:normal;\">additional permissions on material, added by you to a covered work,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">for which you have or can give appropriate copyright permission.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Notwithstanding any other provision of this License, for material you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margi"
                        "n-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">add to a covered work, you may (if authorized by the copyright holders of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">that material) supplement the terms of this License with terms:</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    a) Disclaiming warranty or limiting liability differently from the<"
                        "/span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    terms of sections 15 and 16 of this License; or</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    b) Requiring preservation of specified reasonable legal notices or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  "
                        "  author attributions in that material or in the Appropriate Legal</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    Notices displayed by works containing it; or</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    c) Prohibiting misrepresentation of the origin of that material, or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-fami"
                        "ly:'Courier New,courier'; font-size:10pt; font-style:normal;\">    requiring that modified versions of such material be marked in</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    reasonable ways as different from the original version; or</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    d) Limiting the use for publicity purposes of names of licensors or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; marg"
                        "in-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    authors of the material; or</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    e) Declining to grant rights under trademark law for use of some</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    trade names, trademarks, or service marks; or</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margi"
                        "n-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    f) Requiring indemnification of licensors and authors of that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    material by anyone who conveys the material (or modified versions of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    it) with contractual assumptions of lia"
                        "bility to the recipient, for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    any liability that these contractual assumptions directly impose on</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">    those licensors and authors.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:n"
                        "ormal;\">  All other non-permissive additional terms are considered &quot;further</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">restrictions&quot; within the meaning of section 10.  If the Program as you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">received it, or any part of it, contains a notice stating that it is</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">governed by this License along with a term that is a further</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin"
                        "-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">restriction, you may remove that term.  If a license document contains</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">a further restriction but permits relicensing or conveying under this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">License, you may add to a covered work material governed by the terms</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:"
                        "normal;\">of that license document, provided that the further restriction does</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">not survive such relicensing or conveying.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  If you add terms to a covered work in accord with this section, you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-"
                        "family:'Courier New,courier'; font-size:10pt; font-style:normal;\">must place, in the relevant source files, a statement of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">additional terms that apply to those files, or a notice indicating</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">where to find the applicable terms.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; "
                        "text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Additional terms, permissive or non-permissive, may be stated in the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">form of a separately written license, or stated as exceptions;</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the above requirements apply either way.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margi"
                        "n-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  8. Termination.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may not propagate or modify a covered work except as expressly</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">provided under this License.  Any attempt otherwise to propagate or</span></p>\n"
"<p style=\" margin-top"
                        ":0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modify it is void, and will automatically terminate your rights under</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">this License (including any patent licenses granted under the third</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">paragraph of section 11).</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\""
                        "><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  However, if you cease all violation of this License, then your</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">license from a particular copyright holder is reinstated (a)</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">provisionally, unless and until the copyright holder explicitly and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-famil"
                        "y:'Courier New,courier'; font-size:10pt; font-style:normal;\">finally terminates your license, and (b) permanently, if the copyright</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">holder fails to notify you of the violation by some reasonable means</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">prior to 60 days after the cessation.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-i"
                        "ndent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Moreover, your license from a particular copyright holder is</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">reinstated permanently if the copyright holder notifies you of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">violation by some reasonable means, this is the first time you have</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">received notice of violation of this Licens"
                        "e (for any work) from that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">copyright holder, and you cure the violation prior to 30 days after</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">your receipt of the notice.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  "
                        "Termination of your rights under this section does not terminate the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">licenses of parties who have received copies or rights from you under</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">this License.  If your rights have been terminated and not permanently</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">reinstated, you do not qualify to receive new licenses for the same</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px;"
                        " margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">material under section 10.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  9. Acceptance Not Required for Having Copies.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; tex"
                        "t-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You are not required to accept this License in order to receive or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">run a copy of the Program.  Ancillary propagation of a covered work</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">occurring solely as a consequence of using peer-to-peer transmission</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to receive a copy likewise does not require acc"
                        "eptance.  However,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">nothing other than this License grants you permission to propagate or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">modify any covered work.  These actions infringe copyright if you do</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">not accept this License.  Therefore, by modifying or propagating a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0p"
                        "x;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">covered work, you indicate your acceptance of this License to do so.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  10. Automatic Licensing of Downstream Recipients.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-inden"
                        "t:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Each time you convey a covered work, the recipient automatically</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">receives a license from the original licensors, to run, modify and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">propagate that work, subject to this License.  You are not responsible</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">for enforcing compliance by third parties with this Lic"
                        "ense.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  An &quot;entity transaction&quot; is a transaction transferring control of an</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">organization, or substantially all assets of one, or subdividing an</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-siz"
                        "e:10pt; font-style:normal;\">organization, or merging organizations.  If propagation of a covered</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">work results from an entity transaction, each party to that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">transaction who receives a copy of the work also receives whatever</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">licenses to the work the party's predecessor in interest had or could</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px;"
                        " margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">give under the previous paragraph, plus a right to possession of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Corresponding Source of the work from the predecessor in interest, if</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the predecessor has it or can get it with reasonable efforts.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-s"
                        "tyle:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  You may not impose any further restrictions on the exercise of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">rights granted or affirmed under this License.  For example, you may</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">not impose a license fee, royalty, or other charge for exercise of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">"
                        "<span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">rights granted under this License, and you may not initiate litigation</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">(including a cross-claim or counterclaim in a lawsuit) alleging that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">any patent claim is infringed by making, using, selling, offering for</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">sale, or importing the Program or any portion of it.</span>"
                        "</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  11. Patents.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A &quot;contributor&quot; is a copyright holder who authorizes use under this</span></p>\n"
"<p style=\" m"
                        "argin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">License of the Program or a work on which the Program is based.  The</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">work thus licensed is called the contributor's &quot;contributor version&quot;.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A "
                        "contributor's &quot;essential patent claims&quot; are all patent claims</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">owned or controlled by the contributor, whether already acquired or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">hereafter acquired, that would be infringed by some manner, permitted</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">by this License, of making, using, or selling its contributor version,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0"
                        "px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">but do not include claims that would be infringed only as a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">consequence of further modification of the contributor version.  For</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">purposes of this definition, &quot;control&quot; includes the right to grant</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">pa"
                        "tent sublicenses in a manner consistent with the requirements of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">this License.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Each contributor grants you a non-exclusive, worldwide, royalty-free</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10"
                        "pt; font-style:normal;\">patent license under the contributor's essential patent claims, to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">make, use, sell, offer for sale, import and otherwise run, modify and</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">propagate the contents of its contributor version.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\""
                        "><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  In the following three paragraphs, a &quot;patent license&quot; is any express</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">agreement or commitment, however denominated, not to enforce a patent</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">(such as an express permission to practice a patent or covenant not to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">sue for patent infringement).  To &quot;grant&"
                        "quot; such a patent license to a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">party means to make such an agreement or commitment not to enforce a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">patent against the party.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;"
                        "\">  If you convey a covered work, knowingly relying on a patent license,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">and the Corresponding Source of the work is not available for anyone</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to copy, free of charge and under the terms of this License, through a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">publicly available network server or other readily accessible means,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left"
                        ":0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">then you must either (1) cause the Corresponding Source to be so</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">available, or (2) arrange to deprive yourself of the benefit of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">patent license for this particular work, or (3) arrange, in a manner</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">cons"
                        "istent with the requirements of this License, to extend the patent</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">license to downstream recipients.  &quot;Knowingly relying&quot; means you have</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">actual knowledge that, but for the patent license, your conveying the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">covered work in a country, or your recipient's use of the covered work</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin"
                        "-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in a country, would infringe one or more identifiable patents in that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">country that you have reason to believe are valid.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  If, pursuant to or in connection with a single transaction or</span></"
                        "p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">arrangement, you convey, or propagate by procuring conveyance of, a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">covered work, and grant a patent license to some of the parties</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">receiving the covered work authorizing them to use, propagate, modify</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family"
                        ":'Courier New,courier'; font-size:10pt; font-style:normal;\">or convey a specific copy of the covered work, then the patent license</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">you grant is automatically extended to all recipients of the covered</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">work and works based on it.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te"
                        "xt-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  A patent license is &quot;discriminatory&quot; if it does not include within</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the scope of its coverage, prohibits the exercise of, or is</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">conditioned on the non-exercise of one or more of the rights that are</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">specifically granted under this License.  Y"
                        "ou may not convey a covered</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">work if you are a party to an arrangement with a third party that is</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">in the business of distributing software, under which you make payment</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to the third party based on the extent of your activity of conveying</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te"
                        "xt-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the work, and under which the third party grants, to any of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">parties who would receive the covered work from you, a discriminatory</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">patent license (a) in connection with copies of the covered work</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">conveyed by you (or copies made from those copies), o"
                        "r (b) primarily</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">for and in connection with specific products or compilations that</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">contain the covered work, unless you entered into that arrangement,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">or that patent license was granted, prior to 28 March 2007.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text"
                        "-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Nothing in this License shall be construed as excluding or limiting</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">any implied license or other defenses to infringement that may</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">otherwise be available to you under applicable patent law.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bott"
                        "om:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  12. No Surrender of Others' Freedom.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  If conditions are imposed on you (whether by court order, agreement or</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margi"
                        "n-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">otherwise) that contradict the conditions of this License, they do not</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">excuse you from the conditions of this License.  If you cannot convey a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">covered work so as to satisfy simultaneously your obligations under this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">L"
                        "icense and any other pertinent obligations, then as a consequence you may</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">not convey it at all.  For example, if you agree to terms that obligate you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to collect a royalty for further conveying from those to whom you convey</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the Program, the only way you could satisfy both those terms and this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; m"
                        "argin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">License would be to refrain entirely from conveying the Program.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  13. Use with the GNU Affero General Public License.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px;"
                        " margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Notwithstanding any other provision of this License, you have</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">permission to link or combine any covered work with a work licensed</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">under version 3 of the GNU Affero General Public License into a single</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:n"
                        "ormal;\">combined work, and to convey the resulting work.  The terms of this</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">License will continue to apply to the part which is the covered work,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">but the special requirements of the GNU Affero General Public License,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">section 13, concerning interaction through a network will apply to the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margi"
                        "n-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">combination as such.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  14. Revised Versions of this License.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-i"
                        "ndent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  The Free Software Foundation may publish revised and/or new versions of</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">the GNU General Public License from time to time.  Such new versions will</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">be similar in spirit to the present version, but may differ in detail to</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">address new problems or concerns.</"
                        "span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Each version is given a distinguishing version number.  If the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Program specifies that a certain numbered version of the GNU General</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:no"
                        "rmal;\">Public License &quot;or any later version&quot; applies to it, you have the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">option of following the terms and conditions either of that numbered</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">version or of any later version published by the Free Software</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Foundation.  If the Program does not specify a version number of the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-le"
                        "ft:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">GNU General Public License, you may choose any version ever published</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">by the Free Software Foundation.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  If the Program specifies that a proxy can decide which future</span></p>\n"
"<p style=\" ma"
                        "rgin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">versions of the GNU General Public License can be used, that proxy's</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">public statement of acceptance of a version permanently authorizes you</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">to choose that version for the Program.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:1"
                        "0pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  Later license versions may give you additional or different</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">permissions.  However, no additional obligations are imposed on any</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">author or copyright holder as a result of your choosing to follow a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px"
                        ";\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">later version.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  15. Disclaimer of Warranty.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; fo"
                        "nt-style:normal;\">  THERE IS NO WARRANTY FOR THE PROGRAM, TO THE EXTENT PERMITTED BY</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">APPLICABLE LAW.  EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">HOLDERS AND/OR OTHER PARTIES PROVIDE THE PROGRAM &quot;AS IS&quot; WITHOUT WARRANTY</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO,</span></p>\n"
"<p style=\" margin-top:0px;"
                        " margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">PURPOSE.  THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE PROGRAM</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">IS WITH YOU.  SHOULD THE PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,cou"
                        "rier'; font-size:10pt; font-style:normal;\">ALL NECESSARY SERVICING, REPAIR OR CORRECTION.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  16. Limitation of Liability.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:norma"
                        "l;\">  IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MODIFIES AND/OR CONVEYS</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom"
                        ":0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">USE OR INABILITY TO USE THE PROGRAM (INCLUDING BUT NOT LIMITED TO LOSS OF</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER PROGRAMS),</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font"
                        "-size:10pt; font-style:normal;\">EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">SUCH DAMAGES.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  17. Interpretation of Sections 15 and 16.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New"
                        ",courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">  If the disclaimer of warranty and limitation of liability provided</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">above cannot be given local legal effect according to their terms,</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">reviewing courts shall apply local law that most closely approximates</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-b"
                        "lock-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">an absolute waiver of all civil liability in connection with the</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">Program, unless a warranty or assumption of liability accompanies a</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">copy of the Program in return for a fee.</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bot"
                        "tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Courier New,courier'; font-size:10pt; font-style:normal;\">                     END OF TERMS AND CONDITIONS</span></p></body></html>", None))
        self.toolBox.setItemText(self.toolBox.indexOf(self.page_2), QCoreApplication.translate("MainWindow", u"GPL General Public License", None))
        self.tab_Main.setTabText(self.tab_Main.indexOf(self.tab_AboutLicense), QCoreApplication.translate("MainWindow", u"Geometry, About, License", None))
    # retranslateUi

