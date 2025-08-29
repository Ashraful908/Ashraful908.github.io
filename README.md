# 3D Amusement Park

A Python OpenGL implementation of a 3D amusement park with various rides, animations, and interactive features.

## Features

- **Rides**:
  - Ferris Wheel with rotating seats
  - Orbiter ride with tilting arms
  - Complex Orbiter with multiple rotating units
  - Pirate Boat with swinging motion
  - Sky Drop tower ride

- **Environment**:
  - Day/Night cycle with dynamic skybox
  - Multiple spot lights with individual controls
  - Cafeteria with food stalls (Pizza Hut, Ice Cream Parlor, Dunkin' Donuts)
  - Trees, benches, and decorative elements
  - Animated flags using Bezier curves
  - Balloon carts with Bezier-curved balloons

- **Interactive Controls**:
  - Camera movement and rotation
  - Individual ride controls
  - Light switches
  - Gate animations

## Installation

1. Install Python 3.8 or higher
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Controls

### Camera Controls
- **W/S**: Move camera up/down
- **A/D**: Move camera left/right
- **I/O**: Zoom in/out
- **J/N**: Move reference point up/down
- **B/M**: Move reference point left/right
- **K/L**: Move reference point forward/backward
- **Q**: Reset camera to default position

### Ride Controls
- **1**: Toggle Orbiter
- **2**: Toggle Ferris Wheel
- **3**: Toggle Sky Drop
- **4**: Toggle Complex Orbiter
- **5**: Toggle Pirate Boat

### Light Controls
- **6-9**: Toggle Spotlights 1-4

### Other Controls
- **0**: Toggle Day/Night mode
- **G**: Open/Close gates
- **Z**: Show/Hide Bezier curve control points
- **ESC**: Exit application

## Project Structure

- `main.py`: Main application entry point
- `amusement_park.py`: Core functionality, basic shapes, and utilities
- `rides.py`: All ride implementations
- `decorations.py`: Environmental decorations and buildings
- `bezier_objects.py`: Bezier curve implementations for flags and balloons
- `textures/`: Directory for texture images (create this and add your texture files)

## Notes

- Textures should be placed in a `textures/` directory
- The application requires OpenGL-compatible graphics hardware
- For best performance, ensure graphics drivers are up to date

## Credits

This is a Python port of a C++ OpenGL amusement park project, reimplemented using PyOpenGL with improved structure and organization.