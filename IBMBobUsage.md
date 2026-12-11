
# IBM BOB USAGE GUIDE

# Project 9: Stage Backdrop Depth Grid

## 1. Project Overview

Stage Backdrop Depth Grid is a Python Tkinter-based desktop application for managing theatre backdrop panels and organizing their positions according to stage depth.

The application provides an interactive stage grid that allows users to arrange, reposition, update, and remove backdrop panels.

## 2. Technology Stack

- Python 3
- Tkinter
- JSON
- File Handling
- Object-Oriented Programming

## 3. Project Files

- main.py
- README.md
- IBMBobUsage.md
- backdrop_layout.json

## 4. Core Functional Requirements

### Backdrop Management

- Add backdrop panels.
- Update selected backdrop details.
- Remove selected backdrop panels.
- Assign unique IDs.
- Maintain a backdrop inventory.

### Stage Grid

- Display a 12-column and 8-row stage grid.
- Display coordinate labels.
- Visualize backdrop panels.
- Support different backdrop dimensions.
- Allow drag-and-drop repositioning.

### Depth Management

- Support depth levels from 1 to 10.
- Levels 1–5 represent rear stage panels.
- Levels 6–10 represent front stage panels.
- Display depth information on each backdrop.
- Render panels in depth order.

### Dashboard Statistics

Display:
- Total Backdrops.
- Number of Unique Depth Levels.
- Front Panels.
- Rear Panels.

### Data Management

- Save layouts in JSON format.
- Load existing JSON layouts.
- Preserve backdrop IDs.
- Restore saved positions.
- Handle missing and invalid files safely.

## 5. User Interface Requirements

Build a modern, dark-themed desktop interface.

Include:

1. Application heading.
2. Backdrop controls.
3. Backdrop Name field.
4. X Position field.
5. Y Position field.
6. Width field.
7. Height field.
8. Depth Level field.
9. Add Backdrop button.
10. Update Selected button.
11. Remove Selected button.
12. Backdrop Inventory.
13. Interactive Stage Canvas.
14. Save Layout button.
15. Load Layout button.
16. Clear Stage button.
17. Reset button.
18. Statistics dashboard.

Use a professional theatre-inspired design with blue panels, clear labels, and contrasting buttons.

## 6. Validation Requirements

- Backdrop names cannot be empty.
- Width and height must be positive.
- Coordinates must remain within stage boundaries.
- Depth levels must be between 1 and 10.
- IDs must be unique.
- Invalid inputs must display appropriate messages.
- Invalid JSON files must not crash the application.
- Missing files must be handled gracefully.

## 7. Testing Requirements

Perform the following tests:

1. Add one backdrop.
2. Add multiple backdrops.
3. Update a selected backdrop.
4. Remove a selected backdrop.
5. Select a backdrop from inventory.
6. Drag a backdrop to another position.
7. Test different depth levels.
8. Test stage boundary validation.
9. Test invalid dimensions.
10. Save a stage layout.
11. Load a saved layout.
12. Verify restored backdrop positions.
13. Test duplicate IDs in JSON.
14. Test invalid JSON files.
15. Clear all stage backdrops.
16. Reset the application.

## 8. Expected Results

The application should launch successfully.

Users should be able to manage theatre backdrop panels through a visual stage grid.

The dashboard should display accurate statistics.

Backdrop positions and depth levels should be saved and restored correctly.

All buttons should perform their intended operations.

## 9. Code Quality Requirements

- Use clean Python code.
- Follow object-oriented programming principles.
- Separate application functionality into methods.
- Use meaningful variable names.
- Implement exception handling.
- Avoid unnecessary code duplication.
- Maintain readable code.
- Ensure compatibility with Python 3.

## 10. Final Verification

Before marking the project complete:

- Verify all required files exist.
- Verify Python imports.
- Run main.py.
- Verify that the GUI opens.
- Test all buttons.
- Test drag-and-drop.
- Test backdrop positioning.
- Test depth ordering.
- Test JSON saving.
- Test JSON loading.
- Verify that invalid inputs are handled.
- Confirm that no unexpected runtime errors occur.

## 11. Completion Criteria

The project is complete when:

- The desktop application launches.
- Backdrops can be added, edited, and removed.
- The stage grid displays backdrop positions.
- Drag-and-drop works.
- Depth levels are displayed correctly.
- Statistics update correctly.
- JSON persistence works.
- Validation works.
- All essential test cases pass.

END OF IBM BOB USAGE GUIDE
