#Agents in ABM are entities that have behaviours and interact with each other.
#This module defines Agents, and specifically Cells. This is based off of Biodynamo's agent class.
#The agents have a unique identifier (uid), a list of behaviours, a time to live (ttl), and an agent type.
# The Cell class inherits from Agent and has an additional attribute for cell type.
#These classes are a mockup of Biodynamo's agent class and are meant to be used in the editor view to create and manipulate agents in the simulation.
#agent.py
from numpy import random

import pyvista as pv

class Agent:
    def __init__(self):
        self.uid = 0
        self.behaviours = []
        self.diameter = 30
        self.time_to_live = 0
        self.agent_type = None
        self.position = [0, 0, 0]
        self.parent = None
        self.shape = pv.Sphere(
            radius=self.diameter/2, # radius
            center=(self.position[0], self.position[1], self.position[2]) # postion on the grid

        )

        self.actor = None  # This will hold the PyVista actor for visualization

    def set_position(self, x, y, z):
        self.position = [x, y, z]
        self.shape.center = (x, y, z) # Update the position of the shape as well


    def set_time_to_live(self, ttl):
        self.time_to_live = ttl

    def set_agent_type(self, agent_type):
        self.agent_type = agent_type


    def move(self, dx, dy, dz):

        self.position[0] += dx
        self.position[1] += dy
        self.position[2] += dz

        self.set_position(self.position[0], self.position[1], self.position[2])  # Update the position of the agent#
        if self.actor:
            self.actor.SetPosition(self.position)  # Update the position of the actor in the plotter
        print(f"Cell is at position,{self.shape.center}")

    def secrete(self):
        print("The cell is secreting a substance")

    def add_behaviour(self, behaviour):

            self.behaviours.append(behaviour)

    def remove_behaviour(self, behaviour):
        self.behaviours.remove(behaviour)

    def get_behaviours(self):
        return self.behaviours


class Cell(Agent):
    def __init__(self, diameter):
        super().__init__()
        self.cell_type = None

        self.diameter = diameter  # This is the default diameter from BioDynaMo

    def set_cell_type(self, cell_type):
        self.cell_type = cell_type

    def cell_division(self):
        if self.diameter > 40:

            self.diameter /= 2 # Diameter is halved when cell divides and child is created
            daughter_cell = Cell(self.diameter) # child starts with same diameter
            daughter_cell.set_cell_type(self.cell_type) # child inherits parent attributes
            daughter_cell.behaviours = self.behaviours.copy()
            daughter_cell.set_position(self.position[0] + 15, self.position[1], self.position[2])

            daughter_cell.set_cell_type(self.cell_type)
            daughter_cell.uid = len(self.simulation.agents)  # Set a unique UID for the new cell
            print(f"Cell {self.uid} has divided to create Cell {daughter_cell.uid}.")
            return daughter_cell

        return None

    def cell_death(self):
        if self.time_to_live < 1:
            print(f"Cell {self.uid} has died.")
            return True

    def cell_growth(self):
        self.diameter += 1
        # This is a placeholder for the cell growth behavior
        self.shape = pv.Sphere(radius=self.diameter/2, center=tuple(self.position))
        print(f"Cell {self.uid} grew to {self.diameter}")

        if self.actor:
            self.actor.SetScale(self.diameter/30)  # Update the scale of the actor based on the new diameter

class Simulation:
    def __init__(self):
        self.agents = []
        self.duration = 0
        self.elapsed_time = 0
        self.plotter = None

    def add_agent(self, agent):
        agent.simulation = self
        agent.plotter = self.plotter  # Link the agent to the simulation
        self.agents.append(agent)


    def remove_agent(self, agent):
        self.agents.remove(agent)

    def get_agents(self):
        return self.agents

    def set_duration(self, duration):
        # This is the total time the simulation will run for. This will be used in the timestep parameters for Pyvista's animation function.
        self.duration = duration

    def start_timer(self, plotter, duration):
      """Start the timer event on the plotter to periodically run simulation_step"""
      self.plotter = plotter  # Link the plotter
      self.plotter.add_timer_event(
        max_steps=duration * 2,  # Total number of steps (duration in steps)
        duration=500,  # Time between updates in ms
        callback=self.simulation_step
      )


    def redraw_scene(self):

      self.plotter.render()

    def simulation_step(self, step):
      new_cells = []
      if self.elapsed_time >= self.duration:
        print("Simulation ended.")
        return  True# Stop the simulation when time runs out

      for cell in self.agents:
        if "Move" in cell.get_behaviours():
          cell.move(random.randint(1,5),random.randint(1,5),random.randint(1,5))
        if "Grow" in cell.get_behaviours():
          cell.cell_growth()
        if "Divide" in cell.get_behaviours():
          daughter = cell.cell_division()

          if daughter:
            new_cells.append(daughter)

      self.agents.extend(new_cells)

      self.redraw_scene()
      self.elapsed_time+=1
      return False


"""
class behaviour:
NO LONGER USED IN PLACE OF FUNCTIONS
    def __init__(self, name):
        self.name = name

    def secretion(self):
        # This is a placeholder for the secretion behavior
        print(f"Behaviour {self.name} is secreting.")

    def movement(self):
        # This is a placeholder for the movement behavior
        print(f"Behaviour {self.name} is moving.")

    def division(self, diameter):
        # This is a placeholder for the division behavior
        if diameter > 30:
            print(f"Behaviour {self.name} is dividing.")


    def death(self, ttl):
        # This is a placeholder for the death behavior
        if ttl < 1:
            print(f"Behaviour {self.name} is dying.")

    def attraction(self, other_agent):
        # This is a placeholder for the attraction behavior
        print(f"Behaviour {self.name} is attracting Agent {other_agent.uid}."
    )

    def repulsion(self, other_agent):
        # This is a placeholder for the repulsion behavior
        print(f"Behaviour {self.name} is repulsing Agent {other_agent.uid}.")
"""
