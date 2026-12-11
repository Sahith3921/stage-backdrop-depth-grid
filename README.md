
# Stage Backdrop Depth Grid

## Project Overview

Stage Backdrop Depth Grid is a Python Tkinter desktop application designed to help theatre stage managers organize backdrop panels and visualize their positions at different stage depth levels.

The application provides an interactive grid where users can add, update, remove, and reposition backdrops.

## Objectives

- Manage theatre backdrop panels.
- Visualize stage depth and backdrop placement.
- Organize backdrops according to depth levels.
- Make stage arrangement easier.
- Save and load stage layouts.

## Technologies Used

- Python 3
- Tkinter
- JSON
- File Handling
- Object-Oriented Programming

## Features

1. Add Backdrop
2. Update Selected Backdrop
3. Remove Selected Backdrop
4. Interactive Stage Grid
5. Drag-and-Drop Positioning
6. Depth Level Management
7. Backdrop Inventory
8. Total Backdrop Statistics
9. Front and Rear Panel Statistics
10. Save Layout
11. Load Layout
12. Clear Stage
13. Reset Stage
14. Input Validation
15. Exception Handling

## Project Structure

Stage_Backdrop_Depth_Grid/
│
├── main.py
├── README.md
├── IBMBobUsage.md
└── backdrop_layout.json

## Installation

Python 3 must be installed.

Tkinter is included with most standard Python installations.

No additional third-party packages are required.

## How to Run

Open the project folder in VS Code.

Open the terminal and execute:

```bash
python main.py
```

The Stage Backdrop Depth Grid application will launch.

## How to Use

### Step 1: Add Backdrop

Enter:
- Backdrop Name
- X Position
- Y Position
- Width
- Height
- Depth Level

Click ADD BACKDROP.

### Step 2: Update Backdrop

Select a backdrop from the inventory.

Modify its details and click UPDATE SELECTED.

### Step 3: Reposition Backdrop

Drag a backdrop on the stage canvas to change its position.

### Step 4: Remove Backdrop

Select a backdrop and click REMOVE SELECTED.

### Step 5: Save Layout

Click SAVE LAYOUT and select a location for the JSON file.

### Step 6: Load Layout

Click LOAD LAYOUT and select a previously saved JSON file.

## Depth Management

Depth levels range from 1 to 10.

- Levels 1–5: Rear stage panels.
- Levels 6–10: Front stage panels.

Higher depth levels are drawn above lower depth levels.

## Input Validation

The application validates:

- Empty backdrop names.
- Invalid numerical values.
- Negative dimensions.
- Invalid coordinates.
- Stage boundary violations.
- Invalid depth levels.
- Duplicate IDs during loading.
- Invalid JSON data.

## Expected Output

A desktop application with an interactive theatre stage grid.

Users can manage backdrop inventory, visualize depth arrangements, reposition panels, and save or reload layouts.

## Future Enhancements

- Multiple stage layouts.
- Backdrop overlap detection.
- Automatic depth ordering.
- Export stage layouts as PDF.
- Backdrop collision warnings.
- Undo and redo operations.

## Author

Developed as a theatre stage-management utility project.

## License

Educational project.
