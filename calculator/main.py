# imports
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QGridLayout, QPushButton


# app settings
app = QApplication([])
main_window = QMainWindow()
main_window.setWindowTitle("Calculator")
main_window.resize(300, 400)

# All objects
textbox = QLineEdit()
grid = QGridLayout()

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]
clear = QPushButton("C")
delete = QPushButton("DEL")


def button_click():
    button = app.sender()
    text = button.text()
    if text == "=":
        symbol = textbox.text()
        try:
            result = eval(symbol)
            textbox.setText(str(result))
        except Exception as e:
            print("Error:", e)
    elif text == "C":
        textbox.setText("")
    elif text == "DEL":
        current_text = textbox.text()
        textbox.setText(current_text[:-1])
    else:
        current_text = textbox.text()
        textbox.setText(current_text + text)


# design
master_layout = QVBoxLayout()
master_layout.addWidget(textbox)

row = 0
col = 0
for text in buttons:
    button = QPushButton(text)
    button.clicked.connect(button_click)
    grid.addWidget(button, row, col)
    col += 1
    if col > 3:
        col = 0
        row += 1

master_layout.addLayout(grid)

button_row = QHBoxLayout()
button_row.addWidget(clear)
button_row.addWidget(delete)
clear.clicked.connect(button_click)
delete.clicked.connect(button_click)

master_layout.addLayout(button_row)

central_widget = QWidget()
central_widget.setLayout(master_layout)
main_window.setCentralWidget(central_widget)

# show/run
main_window.show()
app.exec()
