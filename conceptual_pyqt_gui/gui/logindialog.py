import sys
import os
from os import path
import PyQt5.QtWidgets as qtw
import PyQt5.QtCore as qtc
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QLineEdit

class LoginDialog(qtw.QMainWindow):

    def __init__(self):
        super(LoginDialog, self).__init__()

        #https://pyinstaller.org/en/stable/runtime-information.html
        abs_path = path.abspath(path.dirname(__file__))
        ui_path = path.join(abs_path,'ui_files', 'logindialog.ui')
        loadUi(ui_path, self)

        #UI attributes have become class attributes via self
        self.login_button.clicked.connect(self.login_function)

        # Ensure that password is not visible
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.signup_button.clicked.connect(self.go_to_signup)