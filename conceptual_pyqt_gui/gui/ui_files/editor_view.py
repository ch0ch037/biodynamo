# main.py
import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from pyvistaqt import QtInteractor
import pyvista as pv
from pyvista import Sphere

UI_FILE = "/home/choolwe/Desktop/Conceptual GUI for biodynamo/PyDynamo/gui/ui_files/editor_view.ui"  # adjust path

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi(UI_FILE, self)  # loads widgets as attributes

        # 'widget' is the placeholder you created in the .ui (objectName "widget")
        # make sure it exists
        placeholder = getattr(self, "widget", None)
        if placeholder is None:
            raise RuntimeError("Placeholder widget named 'widget' not found in UI")

        # create a layout if the placeholder has none, then add the QtInteractor
        if placeholder.layout() is None:
            placeholder.setLayout(QVBoxLayout())

        self.plotter = QtInteractor(placeholder)
        # Add the QtInteractor's QWidget (interactor) to the placeholder layout
        placeholder.layout().addWidget(self.plotter.interactor)

        # optional: initialize scene and state
        self.plotter.set_background("white")
        self.plotter.add_axes()
        self._actors = []

        # wire UI buttons (names from your .ui)
        self.create_cell_button.clicked.connect(self.add_sphere_at_center)
        self.delete_cell_button.clicked.connect(self.clear_spheres)
        self.edit_cell_button.clicked.connect(self.add_random_spheres)

    def add_sphere_at_center(self):
        sphere = Sphere(radius=0.1, center=(0, 0, 0))
        actor = self.plotter.add_mesh(sphere, color="red", smooth_shading=True)
        self._actors.append(actor)
        self.plotter.reset_camera()
        self.plotter.render()

    def add_random_spheres(self):
        import numpy as np
        for _ in range(5):
            c = tuple(np.random.uniform(-1, 1, 3))
            s = Sphere(radius=float(np.random.uniform(0.03, 0.2)), center=c)
            a = self.plotter.add_mesh(s, color=np.random.choice(["red","green","blue"]))
            self._actors.append(a)
        self.plotter.reset_camera(); self.plotter.render()

    def clear_spheres(self):
        for a in list(self._actors):
            try:
                self.plotter.remove_actor(a)
            except Exception:
                pass
        self._actors.clear()
        self.plotter.render()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())
