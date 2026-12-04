# Elevator FSM Simulation | Theory of Computation

## Project Overview

The Elevator FSM Simulation is a desktop-based application developed using Python and Tkinter as part of the Theory of Computation (ToC) coursework.

The project demonstrates the practical implementation of a Finite State Machine (FSM) through an interactive Elevator Control System. Users can select their desired floor and observe the elevator's movement, state transitions, and working process through a graphical interface.

## Objectives

- Understand the practical implementation of Finite State Machines.
- Simulate real-world elevator operations.
- Demonstrate state transitions using user inputs.
- Visualize elevator movement through a graphical interface.
- Connect theoretical concepts of automata with practical applications.

## Features

- Interactive graphical user interface.
- Destination floor selection.
- Elevator upward and downward movement.
- FSM state representation.
- Transition diagram visualization.
- Elevator model representation.
- Movement progress and status display.
- Destination arrival indication.

## Technologies Used

- **Programming Language:** Python
- **GUI Library:** Tkinter
- **Additional Library:** ttk (Tkinter themed widgets)
- **Core Concept:** Finite State Machine (FSM)

## FSM States

| State | Description |
|---|---|
| IDLE | Elevator is waiting for input. |
| UP | Elevator moves towards a higher floor. |
| DOWN | Elevator moves towards a lower floor. |
| ARRIVED | Elevator reaches the selected destination. |

## Working Process

1. The elevator starts in the IDLE state.
2. The user selects a destination floor.
3. The system compares the current floor with the destination floor.
4. The FSM determines the direction of movement.
5. The elevator enters the UP or DOWN state.
6. The interface displays the movement and progress.
7. When the destination is reached, the ARRIVED state is displayed.
8. The elevator returns to the IDLE state.

## How to Run the Project

### Requirements
- Python 3.x
- Tkinter (usually included with standard Python installations)

### Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/divyakumari62/Elevator-FSM-Simulation.git
   ```

2. Open the project folder:

   ```bash
   cd Elevator-FSM-Simulation
   ```

3. Run the Python file:

   ```bash
   python TocProject.py
   ```

4. The Elevator Control System window will open.

5. Select a destination floor and observe the simulation.

## Theory of Computation Concepts

- Finite State Machine (FSM)
- States and Transitions
- Input and Output
- State Transition Diagram
- State-based system design

## Project Purpose

This project was developed as an academic project for the Theory of Computation subject to demonstrate how Finite State Machines can be applied to a real-world elevator control system.

## Author

**Divya Kumari**

GitHub: https://github.com/divyakumari62
