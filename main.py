import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QWidget, QComboBox, QLineEdit, QVBoxLayout, \
    QHBoxLayout


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        mainWidget = QWidget()
        mainWidget.setStyleSheet("background-color: #7F55B1;")
        mainLayout = QHBoxLayout()

        stuffWidget = QWidget()
        stuffWidget.setStyleSheet("background-color: #9B7EBD;")
        stuffWidget.setFixedSize(900, 500)
        stuffLayout = QHBoxLayout()
        layout1 = QVBoxLayout()
        self.dropDown1 = QComboBox()
        self.line1 = QLineEdit()
        layout1.addWidget(self.dropDown1)
        layout1.addWidget(self.line1)

        layout2 = QVBoxLayout()
        self.dropDown2 = QComboBox()
        self.line2 = QLineEdit()
        layout2.addWidget(self.dropDown2)
        layout2.addWidget(self.line2)

        self.dropdowns = [self.dropDown1, self.dropDown2]
        for d in self.dropdowns:
            d.addItem(QIcon("ua.png"), "hrn")
            d.addItem(QIcon("us.png"), "$")
            d.addItem(QIcon("eu.png"), "eur")

            d.setStyleSheet("""
            QComboBox{
            background-color: #9B7EBD;
            color: #FFE1E0;
            border: 3px solid #7F55B1;
            border-radius: 5px;
            padding: 4px;
            padding-right: 5px;
            font: 20px;
            }
            
            QComboBox::drop-down {
            width: 25px;
            }
            
            QComboBox QAbstractView {
        
            }
            """)

        buttonLayout = QHBoxLayout()
        self.confirmButton = QPushButton("ok")
        buttonLayout.addWidget(self.confirmButton)

        stuffLayout.addLayout(layout1)
        stuffLayout.addLayout(buttonLayout)
        stuffLayout.addLayout(layout2)
        stuffWidget.setLayout(stuffLayout)

        mainLayout.addWidget(stuffWidget)
        mainWidget.setLayout(mainLayout)
        self.setCentralWidget(mainWidget)
        self.showMaximized()

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()