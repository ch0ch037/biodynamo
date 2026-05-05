from agent import Cell
from PyQt5.QtWidgets import QDialog, QDialogButtonBox, QComboBox

def create_cell():
    diametter = float(input("Enter the diameter of the cell: "))
    x_position = float(input("Enter the x position of the cell: "))
    y_position = float(input("Enter the y position of the cell: "))
    z_position = float(input("Enter the z position of the cell: "))
    ttl = float(input("Enter the time to live of the cell: "))

    cell = Cell(diametter)
    cell.set_position(x_position, y_position, z_position)
    cell.set_time_to_live(ttl)
    
    print(f"Cell created with diameter {cell.diameter}, position ({cell.position[0]}, {cell.position[1]}, {cell.position[2]}), and time to live {cell.time_to_live}.")
def menu():
    print("Welcome to the CLI testing menu!\n" \
    "Please select an option:\n" \
    "1. Create a new cell\n" \
    "2. View existing cells\n" \
    "3. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        create_cell()
    elif choice == 2:
        print("Existing cells:")
        # Here you would typically list existing cells from a database or in-memory storage
    elif choice == 3:
        print("Exiting the testing menu. Goodbye!")
    else:
        print("Invalid choice. Please try again.")
    
menu()