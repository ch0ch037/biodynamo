import subprocess
import sys
from PyQt5 import uic
import PyQt5.QtWidgets as qtw
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QLineEdit, QFileDialog, QMainWindow, QDialog
from PyQt5.QtCore import QProcess, QCoreApplication
import os
import re

class view_bdm_exmaples_window(QMainWindow):
  def __init__(self, stack):
    super().__init__()

    self.stack = stack
    uic.loadUi('./ui_files/view_bdm_examples.ui', self)
    self.setWindowTitle("Biodynamo Examples")


    self.btn_back_home.clicked.connect(self.go_home)

    self.btn_run_cell_division.clicked.connect(lambda: self.open_demo("cell_division"))
    self.btn_run_mars.clicked.connect(lambda: self.open_demo("mars"))
    self.btn_run_tumor_concept.clicked.connect(lambda: self.open_demo("tumor_concept"))
    self.btn_run_diffusion.clicked.connect(lambda: self.open_demo("diffusion"))
  
  def go_home(self):
      self.stack.setCurrentIndex(0)

  def open_demo(self, demo_name):
        dialog = SimulationOutputDialog(demo_name, self)
        dialog.exec_()


class SimulationOutputDialog(qtw.QDialog):
    def __init__(self, demo_name, parent=None):
        super().__init__(parent)

        self.setWindowTitle(f"Running: {demo_name}")
        self.resize(600, 400)

        self.demo_name = demo_name
        self.process = QProcess()

        self.output = qtw.QPlainTextEdit()
        self.output.setReadOnly(True)

        layout = qtw.QVBoxLayout()
        layout.addWidget(self.output)
        self.setLayout(layout)

        btn_close = qtw.QPushButton("Close")
        btn_close.clicked.connect(self.close)
        layout.addWidget(btn_close)

        self.process.readyReadStandardOutput.connect(self.handle_stdout)
        self.process.readyReadStandardError.connect(self.handle_stderr)
        self.process.finished.connect(self.finished)

        self.run_demo()


    def message(self, text):
        self.output.appendPlainText(text)
        self.output.verticalScrollBar().setValue(
            self.output.verticalScrollBar().maximum()
        )

    def handle_stdout(self):
        data = self.process.readAllStandardOutput()
        self.message(bytes(data).decode())

    def handle_stderr(self):
        data = self.process.readAllStandardError()
        self.message(bytes(data).decode())


    def run_demo(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        demo_directory = os.path.abspath(
            os.path.join(current_dir, "..", "..", "demo", self.demo_name)
        )
        bdm_script = os.path.abspath(
            os.path.join(current_dir, "..", "..", "build", "bin", "thisbdm.sh")
        )

        self.message(f"=== Running demo: {self.demo_name} ===")

        command = f"""
        source {bdm_script} &&
        cd {demo_directory} &&
        bdm build &&
        bdm run && bdm view
        """

        self.process.start("bash", ["-c", command])