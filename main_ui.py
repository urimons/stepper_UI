# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.6.0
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QHBoxLayout,
    QHeaderView, QLCDNumber, QLabel, QListView,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QSlider, QStatusBar, QTableView, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setWindowModality(Qt.ApplicationModal)
        MainWindow.resize(609, 593)
        icon = QIcon()
        icon.addFile(u"stage_icon.ico", QSize(), QIcon.Normal, QIcon.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setAnimated(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_9 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.verticalSlider = QSlider(self.centralwidget)
        self.verticalSlider.setObjectName(u"verticalSlider")
        self.verticalSlider.setEnabled(False)
        self.verticalSlider.setMaximum(15000)
        self.verticalSlider.setOrientation(Qt.Vertical)

        self.horizontalLayout_7.addWidget(self.verticalSlider)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.MoveToTOPBtn = QPushButton(self.centralwidget)
        self.MoveToTOPBtn.setObjectName(u"MoveToTOPBtn")
        font = QFont()
        font.setBold(False)
        self.MoveToTOPBtn.setFont(font)

        self.verticalLayout_2.addWidget(self.MoveToTOPBtn)

        self.MoveToINSERT_MOUSEBtn = QPushButton(self.centralwidget)
        self.MoveToINSERT_MOUSEBtn.setObjectName(u"MoveToINSERT_MOUSEBtn")

        self.verticalLayout_2.addWidget(self.MoveToINSERT_MOUSEBtn)

        self.MoveToBOTTOMBtn = QPushButton(self.centralwidget)
        self.MoveToBOTTOMBtn.setObjectName(u"MoveToBOTTOMBtn")

        self.verticalLayout_2.addWidget(self.MoveToBOTTOMBtn)


        self.verticalLayout_5.addLayout(self.verticalLayout_2)

        self.stateLbl = QLabel(self.centralwidget)
        self.stateLbl.setObjectName(u"stateLbl")
        font1 = QFont()
        font1.setPointSize(20)
        font1.setBold(True)
        self.stateLbl.setFont(font1)
        self.stateLbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout_5.addWidget(self.stateLbl)


        self.horizontalLayout_5.addLayout(self.verticalLayout_5)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.StopBtn = QPushButton(self.centralwidget)
        self.StopBtn.setObjectName(u"StopBtn")

        self.verticalLayout_6.addWidget(self.StopBtn)

        self.CalibrateBtn = QPushButton(self.centralwidget)
        self.CalibrateBtn.setObjectName(u"CalibrateBtn")

        self.verticalLayout_6.addWidget(self.CalibrateBtn)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.JogDownBtn = QPushButton(self.centralwidget)
        self.JogDownBtn.setObjectName(u"JogDownBtn")

        self.horizontalLayout.addWidget(self.JogDownBtn)

        self.JogUpBtn = QPushButton(self.centralwidget)
        self.JogUpBtn.setObjectName(u"JogUpBtn")

        self.horizontalLayout.addWidget(self.JogUpBtn)


        self.verticalLayout_6.addLayout(self.horizontalLayout)

        self.TimeLeftLbl = QLabel(self.centralwidget)
        self.TimeLeftLbl.setObjectName(u"TimeLeftLbl")
        self.TimeLeftLbl.setFont(font1)
        self.TimeLeftLbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout_6.addWidget(self.TimeLeftLbl)


        self.horizontalLayout_5.addLayout(self.verticalLayout_6)


        self.verticalLayout_7.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.Stage_position_lbl = QLabel(self.centralwidget)
        self.Stage_position_lbl.setObjectName(u"Stage_position_lbl")
        self.Stage_position_lbl.setMaximumSize(QSize(16777215, 20))

        self.verticalLayout_3.addWidget(self.Stage_position_lbl)

        self.CurrentPositionLCD = QLCDNumber(self.centralwidget)
        self.CurrentPositionLCD.setObjectName(u"CurrentPositionLCD")
        self.CurrentPositionLCD.setLayoutDirection(Qt.LeftToRight)
        self.CurrentPositionLCD.setAutoFillBackground(False)
        self.CurrentPositionLCD.setFrameShape(QFrame.Box)
        self.CurrentPositionLCD.setFrameShadow(QFrame.Plain)
        self.CurrentPositionLCD.setLineWidth(1)
        self.CurrentPositionLCD.setMidLineWidth(0)
        self.CurrentPositionLCD.setSmallDecimalPoint(False)
        self.CurrentPositionLCD.setDigitCount(5)
        self.CurrentPositionLCD.setMode(QLCDNumber.Dec)
        self.CurrentPositionLCD.setSegmentStyle(QLCDNumber.Flat)
        self.CurrentPositionLCD.setProperty("value", 0.000000000000000)
        self.CurrentPositionLCD.setProperty("intValue", 0)

        self.verticalLayout_3.addWidget(self.CurrentPositionLCD)


        self.horizontalLayout_2.addLayout(self.verticalLayout_3)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stage_position_setpoint_lbl = QLabel(self.centralwidget)
        self.stage_position_setpoint_lbl.setObjectName(u"stage_position_setpoint_lbl")
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.stage_position_setpoint_lbl.sizePolicy().hasHeightForWidth())
        self.stage_position_setpoint_lbl.setSizePolicy(sizePolicy)
        self.stage_position_setpoint_lbl.setMinimumSize(QSize(0, 0))
        self.stage_position_setpoint_lbl.setMaximumSize(QSize(16777215, 20))

        self.verticalLayout.addWidget(self.stage_position_setpoint_lbl)

        self.RequestPositionLCD = QLCDNumber(self.centralwidget)
        self.RequestPositionLCD.setObjectName(u"RequestPositionLCD")
        sizePolicy1 = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.RequestPositionLCD.sizePolicy().hasHeightForWidth())
        self.RequestPositionLCD.setSizePolicy(sizePolicy1)
        self.RequestPositionLCD.setLayoutDirection(Qt.LeftToRight)
        self.RequestPositionLCD.setAutoFillBackground(False)
        self.RequestPositionLCD.setFrameShape(QFrame.Box)
        self.RequestPositionLCD.setFrameShadow(QFrame.Plain)
        self.RequestPositionLCD.setLineWidth(1)
        self.RequestPositionLCD.setMidLineWidth(0)
        self.RequestPositionLCD.setSmallDecimalPoint(False)
        self.RequestPositionLCD.setDigitCount(5)
        self.RequestPositionLCD.setMode(QLCDNumber.Dec)
        self.RequestPositionLCD.setSegmentStyle(QLCDNumber.Flat)
        self.RequestPositionLCD.setProperty("value", 0.000000000000000)
        self.RequestPositionLCD.setProperty("intValue", 0)

        self.verticalLayout.addWidget(self.RequestPositionLCD)


        self.horizontalLayout_2.addLayout(self.verticalLayout)


        self.verticalLayout_7.addLayout(self.horizontalLayout_2)


        self.horizontalLayout_6.addLayout(self.verticalLayout_7)

        self.ManualPositionDial = QSlider(self.centralwidget)
        self.ManualPositionDial.setObjectName(u"ManualPositionDial")
        self.ManualPositionDial.setEnabled(True)
        self.ManualPositionDial.setLayoutDirection(Qt.LeftToRight)
        self.ManualPositionDial.setAutoFillBackground(True)
        self.ManualPositionDial.setMaximum(15000)
        self.ManualPositionDial.setOrientation(Qt.Vertical)
        self.ManualPositionDial.setInvertedAppearance(False)
        self.ManualPositionDial.setInvertedControls(False)

        self.horizontalLayout_6.addWidget(self.ManualPositionDial)


        self.horizontalLayout_7.addLayout(self.horizontalLayout_6)


        self.verticalLayout_9.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.ListScriptView = QListView(self.centralwidget)
        self.ListScriptView.setObjectName(u"ListScriptView")

        self.verticalLayout_4.addWidget(self.ListScriptView)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.StartButton = QPushButton(self.centralwidget)
        self.StartButton.setObjectName(u"StartButton")

        self.horizontalLayout_3.addWidget(self.StartButton)

        self.StopButton = QPushButton(self.centralwidget)
        self.StopButton.setObjectName(u"StopButton")

        self.horizontalLayout_3.addWidget(self.StopButton)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)


        self.horizontalLayout_8.addLayout(self.verticalLayout_4)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.ScriptTableView = QTableView(self.centralwidget)
        self.ScriptTableView.setObjectName(u"ScriptTableView")

        self.verticalLayout_8.addWidget(self.ScriptTableView)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.RepeatCheckBox = QCheckBox(self.centralwidget)
        self.RepeatCheckBox.setObjectName(u"RepeatCheckBox")

        self.horizontalLayout_4.addWidget(self.RepeatCheckBox)

        self.StateMachineStatusLbl = QLabel(self.centralwidget)
        self.StateMachineStatusLbl.setObjectName(u"StateMachineStatusLbl")

        self.horizontalLayout_4.addWidget(self.StateMachineStatusLbl)


        self.verticalLayout_8.addLayout(self.horizontalLayout_4)


        self.horizontalLayout_8.addLayout(self.verticalLayout_8)


        self.verticalLayout_9.addLayout(self.horizontalLayout_8)


        self.horizontalLayout_9.addLayout(self.verticalLayout_9)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 609, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"EPA", None))
        self.MoveToTOPBtn.setText(QCoreApplication.translate("MainWindow", u"Move to TOP", None))
        self.MoveToINSERT_MOUSEBtn.setText(QCoreApplication.translate("MainWindow", u"Move to INSERT mouse", None))
        self.MoveToBOTTOMBtn.setText(QCoreApplication.translate("MainWindow", u"Move to BOTTOM", None))
        self.stateLbl.setText(QCoreApplication.translate("MainWindow", u"StateLabel", None))
        self.StopBtn.setText(QCoreApplication.translate("MainWindow", u"EMERGENCY STOP STAGE!", None))
        self.CalibrateBtn.setText(QCoreApplication.translate("MainWindow", u"Start Calibration", None))
        self.JogDownBtn.setText(QCoreApplication.translate("MainWindow", u"<", None))
        self.JogUpBtn.setText(QCoreApplication.translate("MainWindow", u">", None))
        self.TimeLeftLbl.setText(QCoreApplication.translate("MainWindow", u"00:00:00", None))
        self.Stage_position_lbl.setText(QCoreApplication.translate("MainWindow", u"Stage Position", None))
        self.stage_position_setpoint_lbl.setText(QCoreApplication.translate("MainWindow", u"Stage Position Setpoint", None))
        self.StartButton.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.StopButton.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.RepeatCheckBox.setText(QCoreApplication.translate("MainWindow", u"Repeat", None))
        self.StateMachineStatusLbl.setText(QCoreApplication.translate("MainWindow", u"Running, Time Left: 00:10:00", None))
    # retranslateUi

