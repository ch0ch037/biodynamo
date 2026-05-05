#gui/homepage.py
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QMainWindow, QDialog, QLabel, QApplication, QStackedWidget
from PyQt5 import uic
from editor import *
import sys
from editor import EditorWindow
from create_bdm_project import create_bdm_project
from view_bdm_examples import view_bdm_exmaples_window
from about_page import about_page
import webbrowser
class HomePage(QMainWindow):
    def __init__(self):
        super().__init__()
        self.title = "BioDynaMo Prototype conceptual GUI"
        self.home_widget = QMainWindow()
        uic.loadUi('./ui_files/homepage.ui', self.home_widget)
        self.setWindowTitle(self.title)


        self.widget_stack = QStackedWidget()
        self.editor_window = EditorWindow(self.widget_stack)
        self.view_bdm_examples_window = view_bdm_exmaples_window(self.widget_stack)
        self.create_bdm_project_window = create_bdm_project(self.widget_stack)
        self.about_window = about_page(self.widget_stack)
        self.home_widget.create_project_button.clicked.connect(self.create_project)
        self.home_widget.create_bdm_project_button.clicked.connect(self.create_bdm_project)
        self.home_widget.view_bdm_examples_button.clicked.connect(self.view_bdm_examples)
        self.home_widget.actionBioDynaMo_and_Project_information.triggered.connect(self.show_about)
        self.home_widget.actionGo_to_official_user_guide.triggered.connect(self.go_to_bdm_website)
        self.widget_stack.addWidget(self.home_widget)
        self.widget_stack.addWidget(self.editor_window)
        self.widget_stack.addWidget(self.create_bdm_project_window)
        self.widget_stack.addWidget(self.view_bdm_examples_window)
        self.widget_stack.addWidget(self.about_window)
        self.setCentralWidget(self.widget_stack)

    def create_project(self):
        self.widget_stack.setCurrentWidget(self.editor_window)

    def show_about(self):
        self.widget_stack.setCurrentWidget(self.about_window)

    def create_bdm_project(self):
        self.widget_stack.setCurrentWidget(self.create_bdm_project_window)


    def view_bdm_examples(self):
        self.widget_stack.setCurrentWidget(self.view_bdm_examples_window)

    def go_to_bdm_website(self):
      webbrowser.open("https://www.biodynamo.org/user-guide")


app = QApplication(sys.argv)
homepage = HomePage()
homepage.show()
sys.exit(app.exec_())
