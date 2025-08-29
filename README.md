# 3D Amusement Park - Python OpenGL

A 3D amusement park simulation built with Python and OpenGL, featuring multiple interactive rides and dynamic lighting.

## Features

- **Ferris Wheel**: Rotating wheel with seats and lights
- **Orbiter**: Spinning ride with multiple seats
- **Complex Orbiter**: Advanced spinning ride with multiple arms
- **Sky Drop**: Vertical drop ride with realistic physics
- **Pirate Boat**: Swinging boat ride
- **Dynamic Lighting**: Multiple spotlights with day/night cycle
- **Interactive Camera**: Full 3D camera control
- **Real-time Animations**: Smooth ride animations

## Installation

1. Install Python 3.7 or higher
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python amusement_park.py
```

## Controls

### Camera Movement
- **W/S**: Move camera up/down
- **A/D**: Move camera left/right
- **I/O**: Zoom in/out
- **Q**: Reset camera to default position

### Reference Point Movement
- **J/N**: Move reference point up/down
- **B/M**: Move reference point left/right
- **K/L**: Move reference point forward/backward

### Ride Controls
- **1**: Toggle Orbiter
- **2**: Toggle Ferris Wheel
- **3**: Toggle Sky Drop
- **4**: Toggle Complex Orbiter
- **5**: Toggle Pirate Boat

### Lighting Controls
- **6**: Toggle Spotlight 1
- **7**: Toggle Spotlight 2
- **8**: Toggle Spotlight 3
- **9**: Toggle Spotlight 4
- **0**: Toggle Day/Night cycle

### Other Controls
- **Z**: Show/hide control points
- **G**: Toggle gates
- **ESC**: Exit application

## Technical Details

### Architecture
- **OpenGL**: 3D graphics rendering
- **GLUT**: Window management and input handling
- **GLU**: Utility functions for complex shapes
- **NumPy**: Mathematical operations

### Key Components
- **Material System**: Realistic lighting and materials
- **Animation Engine**: Smooth ride animations
- **Camera System**: Full 3D camera control
- **Lighting System**: Multiple light sources with spotlights
- **Texture System**: Support for textured surfaces

### Performance
- Optimized rendering with display lists
- Efficient matrix operations
- Smooth 60 FPS animations

## File Structure

```
amusement_park.py    # Main application file
requirements.txt     # Python dependencies
README.md           # This file
```

## Troubleshooting

### Common Issues

1. **OpenGL not found**: Install PyOpenGL and PyOpenGL-accelerate
2. **Display issues**: Ensure your graphics drivers support OpenGL 2.0+
3. **Performance problems**: Reduce window size or disable some features

### System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.7 or higher
- **Graphics**: OpenGL 2.0 compatible graphics card
- **Memory**: 4GB RAM minimum

## Development

This project is a Python conversion of a C++ OpenGL amusement park simulation. The original C++ code has been carefully translated to maintain the same visual quality and functionality while using Python's OpenGL bindings.

### Key Conversions
- C++ OpenGL calls → Python PyOpenGL
- C++ arrays → Python lists/NumPy arrays
- C++ pointers → Python references
- C++ GLUT → Python GLUT

## License

This project is for educational purposes. Feel free to modify and extend the code for your own projects.