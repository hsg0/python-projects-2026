# This file is part of the Dashboard project 
# Import modules
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QVBoxLayout, QApplication, QHBoxLayout, QLineEdit, QComboBox, QCheckBox, QRadioButton, QGroupBox, QGridLayout

from random import choice


# Main App Objects and Settings
app = QApplication([])

main_window = QWidget()
main_window.setWindowTitle("Dashboard")
main_window.resize(300,300)


# create all app objects here
title = QLabel("Dashboard")

text1 = QLabel("This is a simple dashboard created with PyQt5.")
text2 = QLabel("You can add more widgets and functionality as needed.")
text3 = QLabel("Feel free to customize the design and layout.")

button1 = QPushButton("Button 1")
button2 = QPushButton("Button 2")
button3 = QPushButton("Button 3")

my_words = ["Hello", "Welcome", "Dashboard", "PyQt5", "Python"]


# all disign here
master_layout = QVBoxLayout()

row1 = QHBoxLayout()
row2 = QHBoxLayout()
row3 = QHBoxLayout()

# add widgets to rows
row1.addWidget(title, alignment=Qt.AlignCenter)
row2.addWidget(text1, alignment=Qt.AlignLeft)
row2.addWidget(text2, alignment=Qt.AlignLeft)
row2.addWidget(text3, alignment=Qt.AlignLeft)

row3.addWidget(button1)
row3.addWidget(button2)
row3.addWidget(button3)

master_layout.addLayout(row1)
master_layout.addLayout(row2)
master_layout.addLayout(row3)

main_window.setLayout(master_layout)

# create all the functions here
def random_word1():
    word = choice(my_words)
    text1.setText(word)
    
def random_word2():
    word = choice(my_words)
    text2.setText(word)
    
def random_word3():
    word = choice(my_words)
    text3.setText(word)
    
    
# events here
button1.clicked.connect(random_word1)
button2.clicked.connect(random_word2)
button3.clicked.connect(random_word3)


# show run the app
main_window.show()
app.exec_()