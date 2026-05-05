#create_bdm_project.py
#When creating a biodynamo(bdm) project, the environement "thisbdm.sh" needs to be sourced to access the bdm environment
#Afterwaards "biodynamo new" will be executed, with the Input dialog being passed as the file name paramenter
# Part of previous attempt but will be kept with new GUI
import subprocess
import sys
import PyQt5.QtWidgets as qtw
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QLineEdit, QFileDialog
from PyQt5.QtCore import QProcess, QCoreApplication
import os
import re



#reference: https://www.pythonguis.com/tutorials/qprocess-external-programs/
class create_bdm_project(qtw.QMainWindow):
    def __init__(self, stack):
        super().__init__()

        self.build = None
        self.project_directory = None
        self.stack = stack
        self.button = qtw.QPushButton("Create Project")
        self.btn_back_home = qtw.QPushButton("Return home")
        self.btn_back_home.clicked.connect(self.go_home)
        self.button.pressed.connect(self.build_biodynamo)
        self.text = qtw.QPlainTextEdit()
        self.text.setReadOnly(True)

        layout = qtw.QVBoxLayout()
        layout.addWidget(self.button)
        layout.addWidget(self.btn_back_home)
        layout.addWidget(self.text)

        widget = qtw.QWidget()
        widget.setLayout(layout)


        self.setCentralWidget(widget)

    def go_home(self):
      self.stack.setCurrentIndex(0)
    def message(self, s):
        self.text.appendPlainText(s)

    def handle_stderr(self):
        data = self.build.readAllStandardError()
        stderr = bytes(data).decode("utf8")
        self.message(stderr)

    def handle_stdout(self):
        data = self.build.readAllStandardOutput()
        stdout = bytes(data).decode("utf8")
        self.message(stdout)

    def handle_state(self, state):
        states = {
            QProcess.NotRunning: 'Not running',
            QProcess.Starting: 'Starting',
            QProcess.Running: 'Running',
        }
        state_name = states[state]
        self.message(f"State changed: {state_name}")

    def process_finished(self):
        self.message("Process finished.")
        self.build = None


    def build_biodynamo(self):
        # Step 1: Ask for project name
        project_name = qtw.QInputDialog.getText(self, 'Input Dialog', 'Enter project name:')[0]

        if not project_name:
            self.message("Error: No project name provided")
            return

        #taken from biodynamo new command python file
        pattern = re.compile(r"^[a-zA-Z]+[a-zA-Z0-9\-_]+$")
        if re.match(pattern, project_name) == False:
            self.message("Error invalid project name!")
            return

        # Step 2: Ask for directory to save the project
        self.project_directory = QFileDialog.getExistingDirectory(
            self,
            "Select directory to create project in",
            os.path.expanduser("~")  # Start in home directory
        )

        if not self.project_directory:
            self.message("Error: No directory selected")
            return

        self.message(f"Project name: {project_name}")
        self.message(f"Project directory: {self.project_directory}")


        current_dir = os.path.dirname(os.path.abspath(__file__))

        bdm_script = os.path.abspath(
            os.path.join(current_dir, "..", "..", "build", "bin", "thisbdm.sh")
        )
        # Create the project in the selected directory
        command = f"cd {self.project_directory} && source {bdm_script} && bdm new {project_name}"

        self.message("Sourcing Biodynamo Environment and creating project...")
        self.build = QProcess()
        # "-c is used to pass the string command to bash"
        self.build.start("bash", ["-c", command])

        self.build.finished.connect(self.process_finished)
        self.build.readyReadStandardOutput.connect(self.handle_stdout)
        self.build.readyReadStandardError.connect(self.handle_stderr)



    def set_project_name(self):
        project_name = qtw.QInputDialog.getText(self, 'Input Dialog', 'Enter project name:')[0]
        return project_name


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = create_bdm_project()

    win.show()
    sys.exit(app.exec_())
