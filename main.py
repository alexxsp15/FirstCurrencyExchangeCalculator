import sys
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QComboBox, QLineEdit, QVBoxLayout, \
    QHBoxLayout, QMessageBox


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
            background-color: #9B7EBD;
            }
            
            QComboBox::down-arrow {
            image: url(C:/pycharm_study/CurrencyExchangeCalculator/icons8-down-arrow-50.png); 
            width: 30px;
            height: 25px;
            }
            
            QComboBox QAbstractItemView {
            border: 3px solid #7F55B1;
            border-radius: 2px;
            }
            """)

        self.lineedits = [self.line1, self.line2]
        for l in self.lineedits:
            l.setPlaceholderText("Enter your value here...")
            l.setFixedSize(400, 40)
            l.setStyleSheet("""
            QLineEdit {
            color: #FFE1E0;
            background-color: #9B7EBD;
            border: 3px solid #7F55B1;
            border-radius: 2px;
            font-size: 20px;
            padding: 4px;
            selection-background-color: #7F55B1; 
            selection-color: #ffffff;  
            }
            """)

        buttonLayout = QHBoxLayout()
        self.confirmButton = QPushButton("ok")
        buttonLayout.addWidget(self.confirmButton)

        self.confirmButton.setFixedSize(80, 80)
        self.confirmButton.setStyleSheet("""
          QPushButton {
          color: #FFE1E0;
          background-color: #7F55B1;
          border: solid 3px;
          border-radius: 40px;
          font-size: 20px;
          }
          
          QPushButton:hover {
          background-color: #8E66C4; 
          }

          QPushButton:pressed {
          background-color: #6B4497; 
          }
          """)

        self.confirmButton.clicked.connect(self.calkulate)

        stuffLayout.addLayout(layout1)
        stuffLayout.addLayout(buttonLayout)
        stuffLayout.addLayout(layout2)
        stuffWidget.setLayout(stuffLayout)

        mainLayout.addWidget(stuffWidget)
        mainWidget.setLayout(mainLayout)
        self.setCentralWidget(mainWidget)
        self.showMaximized()

    def calkulate(self):
        text_value = self.line1.text().strip()

        if not text_value:
            QMessageBox.critical(self, "Error!", "You didn't fill in the fields!")
            return

        try:
            value = float(text_value)
        except ValueError:
            QMessageBox.critical(self, "Error!", "The fields must contain only numbers!")
            return

        chosen_value1 = self.dropDown1.currentIndex()
        chosen_value2 = self.dropDown2.currentIndex()

        dollar = 41.4
        euro = 48.2

        if chosen_value1 == chosen_value2:
            QMessageBox.critical(self, "Error!", "You have selected the same currency!")
            return

        if chosen_value1 == 0:
            if chosen_value2 == 1:
                res = value / dollar
            elif chosen_value2 == 2:
                res = value / euro

        elif chosen_value1 == 1:
            if chosen_value2 == 0:
                res = value * dollar
            elif chosen_value2 == 2:
                res = (value * dollar) / euro

        elif chosen_value1 == 2:
            if chosen_value2 == 0:
                res = value * euro
            elif chosen_value2 == 1:
                res = (value * euro) / dollar

        self.line2.setText(str(round(res, 2)))

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()