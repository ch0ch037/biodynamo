from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QMainWindow, QDialog, QLabel, QApplication, QStackedWidget
from PyQt5 import uic

class about_page(QMainWindow):
    def __init__(self, stack):
        super().__init__()
        self.title = "About Page"
        uic.loadUi('./ui_files/about.ui', self)
        self.setWindowTitle(self.title)
        self.stack = stack
        self.btn_back_to_home.clicked.connect(self.go_home)

    def go_home(self):
        self.stack.setCurrentIndex(0)