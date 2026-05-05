#editor.py
import json
import sys
import numpy as np
import pyvista
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import (
  QApplication, QGridLayout, QLabel, QWidget,
  QHBoxLayout, QVBoxLayout,
  QPushButton, QFrame,
  QDialog, QDoubleSpinBox,
  QComboBox, QListWidget, QListWidgetItem, QSlider, QFileDialog
)
from pyvista import Sphere
from pyvistaqt import QtInteractor
from agent import Agent, Cell, Simulation


class EditorWindow(QWidget):
    def __init__(self,stack):
        super().__init__()
        self.setWindowTitle("Biodynamo Project Editor")
        self.resize(800, 600)
        self.cells = []
        self.simulation = Simulation()
        self.stack = stack


        # Main horizontal layout: left controls, right plot area
        main_layout = QHBoxLayout(self)
        self.setLayout(main_layout)

        # Left: control panel (QFrame with VBox layout)
        control_frame = QFrame()
        control_frame.setFrameShape(QFrame.StyledPanel)
        control_layout = QVBoxLayout(control_frame)
        control_layout.setContentsMargins(8, 8, 8, 8)
        control_layout.setSpacing(8)

        btn_add_agent = QPushButton("Add Agent")
        btn_clear = QPushButton("Clear")
        btn_add_random = QPushButton("Add Random Spheres (5)")
        btn_save = QPushButton("Save Scene")
        btn_load = QPushButton("Load Scene")
        btn_reset_camera = QPushButton("Reset Camera")
        btn_start_simulation = QPushButton("Start Simulation")
        btn_back_to_home = QPushButton("Return home")



        def zoom_changed(value):
            self.plotter.camera_set = True
            self.plotter.camera.zoom(value)  # zoom in/out based on slider value
            self.plotter.render()

        control_layout.addWidget(btn_start_simulation)
        control_layout.addWidget(btn_load)
        control_layout.addWidget(btn_add_agent)
        control_layout.addWidget(btn_add_random)
        control_layout.addWidget(btn_clear)
        control_layout.addWidget(btn_save)
        control_layout.addWidget(btn_back_to_home)
        control_layout.addStretch(1)  # push controls to top

        # Middle: PyVista Plotter embedded in a QFrame
        plot_frame = QFrame()
        plot_frame.setFrameShape(QFrame.StyledPanel)
        plot_layout = QVBoxLayout(plot_frame)
        plot_layout.setContentsMargins(0, 0, 0, 0)

        self.plotter = QtInteractor(plot_frame)
        self.simulation.plotter = self.plotter  # Link the plotter to the simulation
        plot_layout.addWidget(self.plotter.interactor)  # the QWidget
        btn_zoom_in = QPushButton("Zoom in")
        btn_zoom_out = QPushButton("Zoom out")

        btn_zoom_in.clicked.connect(lambda :zoom_changed(1.1))
        btn_zoom_out.clicked.connect(lambda :zoom_changed(0.9))

        #CAMERA CONTROLS LAYOUT
        camera_control_frame = QFrame()
        camera_control_frame.setFrameShape(QFrame.StyledPanel)

        camera_control_frame_layout = QVBoxLayout(camera_control_frame)
        camera_control_frame_layout.setSpacing(8)
        camera_control_frame_layout.setContentsMargins(8,8,8,8)
        camera_control_frame_layout.addWidget(btn_zoom_in)
        camera_control_frame_layout.addWidget(btn_zoom_out)
        camera_control_frame_layout.addWidget(btn_reset_camera)


        # Add frames to main layout
        main_layout.addWidget(control_frame, 0)  # small stretch
        main_layout.addWidget(plot_frame, 1)  # plot gets remaining space
        main_layout.addWidget(camera_control_frame, 0)
        # Scene state
        self._actors = []

        # Connect buttons
        btn_add_agent.clicked.connect(self.create_agent)
        btn_clear.clicked.connect(self.clear_spheres)
        btn_add_random.clicked.connect(self.add_random_spheres)
        btn_reset_camera.clicked.connect(self.plotter.reset_camera)
        btn_start_simulation.clicked.connect(self.show_duration_dialog)
        btn_back_to_home.clicked.connect(self.go_home)
        btn_save.clicked.connect(self.save_scene)
        btn_load.clicked.connect(self.load_scene)

        btn_run_simulation = QPushButton("Run Simulation")
        # Initial camera/background
        self.plotter.set_background("white")
        self.plotter.add_axes()
        self.plotter.show_grid()

    def show_duration_dialog(self):
      # Create the dialog to input duration
      duration_dialog = QDialog(self)
      duration_dialog.setWindowTitle("Set Simulation Duration")

      # Ensure that layout is a QGridLayout
      layout = QGridLayout()

      # Time duration label and input (SpinBox)
      duration_label = QLabel("Duration (in seconds):")

      duration_spinbox = QDoubleSpinBox()
      duration_spinbox.setMinimum(1)  # minimum duration is 1 second
      duration_spinbox.setMaximum(10000)  # maximum duration (adjust as needed)
      duration_spinbox.setValue(10)  # default duration

      # Confirm button
      confirm_button = QPushButton("Start Simulation")
      confirm_button.clicked.connect(lambda: self.start_simulation(duration_spinbox.value(), duration_dialog))

      # Add widgets to layout (Positioning in grid)
      layout.addWidget(duration_label, 0, 0)  # Row 0, Column 0
      layout.addWidget(duration_spinbox, 0, 1)  # Row 0, Column 1
      layout.addWidget(confirm_button, 1, 0, 1, 2)  # Row 1, Span across 2 columns

      # Set the dialog's layout
      duration_dialog.setLayout(layout)
      duration_dialog.exec_()

    def start_simulation(self, duration, dialog):
      # Set the simulation duration
      print(f"Starting simulation for {duration} seconds.")

      # Set the simulation duration in the Simulation class
      self.simulation.set_duration(duration)
      self.simulation.start_timer(self.plotter, duration)
      # Start the timer (this controls the simulation loop)

      # Close the dialog once the user starts the simulation
      dialog.accept()

    def add_sphere_at_center(self):
        sphere = Sphere(radius=0.1, center=(0, 0, 0), theta_resolution=32, phi_resolution=32)
        actor = self.plotter.add_mesh(sphere, color="red", smooth_shading=True)
        self._actors.append(actor)
        self.plotter.reset_camera()
        self.plotter.render()

    def create_agent(self):
        #create the dialog
        create_agent_dialog = QDialog(self)
        create_agent_dialog.setWindowTitle("Create Agent")
        create_agent_dialog_layout = QGridLayout()

        x_position_label = QLabel("X Position:")
        y_position_label = QLabel("Y Position:")
        z_position_label = QLabel("Z Position:")

        cell_type_label = QLabel("Cell Type:")
        cell_behaviours_label = QLabel("Cell Behaviours:")

        # add the attributes(Coordinate inputs, cell type and behaviours)
        x_position_spin = QDoubleSpinBox()
        y_position_spin = QDoubleSpinBox()
        z_position_spin = QDoubleSpinBox()


        cell_type= QComboBox()
        cell_type.addItems(["White blood cell", "Red blood cell", "Cancer cell"])

        cell_behaviours = QListWidget()

        behaviour_options = ["Move", "Divide", "Grow", "Die", "Secrete"]
        for behaviour in behaviour_options:
            item = QListWidgetItem(behaviour)
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Checked)  # Check by default
            cell_behaviours.addItem(item)



        confirm_btn = QPushButton("OK")
        def on_ok():
            x_pos = x_position_spin.value()
            y_pos = y_position_spin.value()
            z_pos = z_position_spin.value()

            cell = Cell(30)
            cell_type_value = cell_type.currentText()

            chosen_behaviours = []
            for i in range(cell_behaviours.count()):
                item = cell_behaviours.item(i)
                if item.checkState() == Qt.Checked:
                    chosen_behaviours.append(item.text())
            cell.set_position(x_pos, y_pos, z_pos)


            if cell_type.currentText() == "White blood cell":
                cell_color = "white"
                cell.set_cell_type("White blood cell")
            if cell_type.currentText() == "Red blood cell":
                cell_color = "red"
                cell.set_cell_type("Red blood cell")

            if cell_type.currentText() == "Cancer cell":
                cell_color = "green"
                cell.set_cell_type("Cancer cell")


            # Here you would create the agent with the specified attributes

            for behaviour in chosen_behaviours:
                cell.add_behaviour(behaviour)

            print(
                f"Created Cell {cell.uid}: type={cell_type_value}, behaviours={chosen_behaviours}, pos=({x_pos}, {y_pos}, {z_pos})")

          # Add to 3D viewport
            actor = self.plotter.add_mesh(cell.shape, color=cell_color, smooth_shading=True)

            cell.actor = actor  # Store the actor reference in the cell for later updates

            self._actors.append(actor)
            self.simulation.add_agent(cell)
            self.plotter.render()

            create_agent_dialog.accept()

        #add the widgets to the layout
        #layout.addWidget(widget, row, column, rowSpan, columnSpan, alignment)
        create_agent_dialog_layout.addWidget(x_position_label, 0, 0)
        create_agent_dialog_layout.addWidget(x_position_spin, 0, 1)
        create_agent_dialog_layout.addWidget(y_position_label, 1, 0)
        create_agent_dialog_layout.addWidget(y_position_spin, 1, 1)
        create_agent_dialog_layout.addWidget(z_position_label, 2, 0)
        create_agent_dialog_layout.addWidget(z_position_spin, 2, 1)
        create_agent_dialog_layout.addWidget(cell_type_label, 3, 0)
        create_agent_dialog_layout.addWidget(cell_type, 3, 1)
        create_agent_dialog_layout.addWidget(cell_behaviours_label, 4, 0)
        create_agent_dialog_layout.addWidget(cell_behaviours, 4, 1)
        create_agent_dialog.setLayout(create_agent_dialog_layout)
        create_agent_dialog_layout.addWidget(confirm_btn, 5, 0, 1, 2) # span across both columns

        confirm_btn.clicked.connect(on_ok)
        create_agent_dialog.exec_()

        #confirm_btn.clicked.connect(on_ok(x_position_spin.value(), y_position_spin.value(), z_position_spin.value(), cell_type.currentText(), cell_behaviours.currentText()))
        # Define the "OK/Confirm" button and its functionality

    "https: // www.pythontutorial.net / pyqt / pyqt - qfiledialog /"
    def save_scene(self):
      file_path, _ = QFileDialog.getSaveFileName(self, "Save Scene","", "JSON Files (*.json)")

      if not file_path:
        return

      data = []

      for cell in self.simulation.get_agents():
        data.append({
          "position": cell.position,
          "behaviours": cell.get_behaviours(),
          "type":getattr(cell, "cell_type", None)
        })

        with open(file_path, "w") as file:
          json.dump(data, file, indent=4)

        print("Scene saved.")

    def load_scene(self):
      file_path, _ = QFileDialog.getOpenFileName(self, "Load Scene", "", "JSON Files (*.json)")
      if not file_path:
        return

      import json

      with open(file_path, "r") as file:
        data = json.load(file)

      self.clear_spheres()
      self.simulation.agents.clear()

      for item in data:
        cell = Cell(30)
        cell.set_position(*item["position"])

        for behaviour in item["behaviours"]:
          cell.add_behaviour(behaviour)

        cell_type = item.get("type")

        if cell_type == "White blood cell":
          color = "white"
        elif cell_type == "Red blood cell":
          color = "red"
        else:
          color = "green"

        actor = self.plotter.add_mesh(cell.shape, color=color)
        cell.actor = actor

        self.simulation.add_agent(cell)
        self._actors.append(actor)

      self.plotter.render()
      print("Scene loaded.")

    def go_home(self):
       self.stack.setCurrentIndex(0)



    def clear_spheres(self):
        for a in list(self._actors):
            try:
                self.plotter.remove_actor(a)
            except Exception:
                pass


        self._actors.clear()
        self.plotter.render()

    def add_random_spheres(self):
        for _ in range(5):
            center = tuple(np.random.uniform(-200, 200, size=3))
            radius = float(np.random.uniform(10, 30))
            sphere = Sphere(radius=radius, center=center, theta_resolution=24, phi_resolution=24)
            actor = self.plotter.add_mesh(sphere, color=np.random.choice(["red","green","blue","orange","purple"]), smooth_shading=True)
            self._actors.append(actor)
        self.plotter.reset_camera()
        self.plotter.render()


