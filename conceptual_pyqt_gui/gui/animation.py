#Sourced from: Pyvista animation documentation
from __future__ import annotations

import pyvista as pv


sphere = pv.Sphere()

pl = pv.Plotter()
actor = pl.add_mesh(sphere)


def callback(step):
    actor.position = [step / 100.0, step / 100.0, 0]
    actor.scale = [step/100, 1,1]


pl.iren.initialize()
pl.add_timer_event(max_steps=2000, duration=500, callback=callback)

cpos = [(0.0, 0.0, 10.0), (0.0, 0.0, 0.0), (0.0, 1.0, 0.0)]
pl.show(cpos=cpos)
