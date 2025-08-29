from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import numpy as np

# Camera-related variables
eyeX, eyeY, eyeZ = -10, 5.0, 100
refX, refY, refZ = 0, 0, 0
windowHeight, windowWidth = 1000, 1000

# Animation variables
alpha = 0.0
theta = 0.0
orbiterAlpha = -45.0
orbiterTheta = 0.0
testTheta = -45.0
pirateBoatTheta = 0.0
cmOrbiterAlpha = 0.0
cmOrbiterTheta = 0.0
skyDropPos = 0.0

# Control flags
bRotate = False
uRotate = False
fanSwitch = False
door1 = False
orbiterFlag = False
testFlag = True
pirateBoatFlag = False
pirateBoatCheck = False
cmOrbiterFlag = False
skyDropFlag = False
upFlag = True
downFlag1 = True
downFlag2 = False
downFlag3 = False
show = False
day = True
switchOne = False
switchTwo = False
switchThree = False
switchFour = False

# Flag animation variables
yf = 0
xf = 0
yflag = False
xflag = False

# Texture IDs
texture_ids = {}

# Color arrays
colors = [
    [1, 0, 0, 0.5, 0, 0],  # red
    [0, 1, 0, 0, 0.5, 0],  # green
    [0, 0, 1, 0, 0, 0.5],  # blue
    [1, 1, 0, 0.5, 0.5, 0]  # yellow
]

# Cube vertices
v_cube = [
    [0.0, 0.0, 0.0],  # 0
    [0.0, 0.0, 3.0],  # 1
    [3.0, 0.0, 3.0],  # 2
    [3.0, 0.0, 0.0],  # 3
    [0.0, 3.0, 0.0],  # 4
    [0.0, 3.0, 3.0],  # 5
    [3.0, 3.0, 3.0],  # 6
    [3.0, 3.0, 0.0]   # 7
]

# Cube indices
quadIndices = [
    [0, 1, 2, 3],  # bottom
    [4, 5, 6, 7],  # top
    [5, 1, 2, 6],  # front
    [3, 7, 4, 0],  # back
    [2, 3, 7, 6],  # right
    [0, 4, 5, 1]   # left
]

# Box vertices
v_box = [
    [0.0, 0.0, 0.0],  # 0
    [3.0, 0.0, 0.0],  # 1
    [0.0, 0.0, 3.0],  # 2
    [3.0, 0.0, 3.0],  # 3
    [0.0, 3.0, 0.0],  # 4
    [3.0, 3.0, 0.0],  # 5
    [0.0, 3.0, 3.0],  # 6
    [3.0, 3.0, 3.0]   # 7
]

# Box indices
BoxquadIndices = [
    [0, 2, 3, 1],
    [0, 2, 6, 4],
    [2, 3, 7, 6],
    [1, 3, 7, 5],
    [1, 5, 4, 0],
    [6, 7, 5, 4]
]

# Pyramid vertices
v_pyramid = [
    [0.0, 0.0, 0.0],
    [0.0, 0.0, 2.0],
    [2.0, 0.0, 2.0],
    [2.0, 0.0, 0.0],
    [1.0, 4.0, 1.0]
]

# Pyramid indices
p_Indices = [
    [4, 1, 2],
    [4, 2, 3],
    [4, 3, 0],
    [4, 0, 1]
]

PquadIndices = [
    [0, 3, 2, 1]
]

# Trapezoid vertices
v_trapezoid = [
    [0.0, 0.0, 0.0],  # 0
    [0.0, 0.0, 3.0],  # 1
    [3.0, 0.0, 3.0],  # 2
    [3.0, 0.0, 0.0],  # 3
    [0.5, 3.0, 0.5],  # 4
    [0.5, 3.0, 2.5],  # 5
    [2.5, 3.0, 2.5],  # 6
    [2.5, 3.0, 0.5]   # 7
]

# Trapezoid indices
TquadIndices = [
    [0, 1, 2, 3],  # bottom
    [4, 5, 6, 7],  # top
    [5, 1, 2, 6],  # front
    [3, 7, 4, 0],  # back
    [2, 3, 7, 6],  # right
    [0, 4, 5, 1]   # left
]

# Bezier curve constants
nt = 60
ntheta = 20
PI = 3.14159265389

def getNormal3p(x1, y1, z1, x2, y2, z2, x3, y3, z3):
    """Calculate normal vector for lighting"""
    Ux = x2 - x1
    Uy = y2 - y1
    Uz = z2 - z1
    
    Vx = x3 - x1
    Vy = y3 - y1
    Vz = z3 - z1
    
    Nx = Uy * Vz - Uz * Vy
    Ny = Uz * Vx - Ux * Vz
    Nz = Ux * Vy - Uy * Vx
    
    glNormal3f(Nx, Ny, Nz)

def materialProperty():
    """Set default material properties"""
    glColor3f(1, 1, 1)
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [1.0, 1.0, 1.0, 1.0]
    mat_diffuse = [1.0, 1.0, 1.0, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [60]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)

def matCurve(difX, difY, difZ, ambfactor=1.0, specfactor=1.0, shine=50):
    """Set material properties for curves"""
    glColor3f(1, 1, 1)
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [difX * ambfactor, difY * ambfactor, difZ * ambfactor, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [60]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)

def drawCube1(difX, difY, difZ, ambX=0, ambY=0, ambZ=0, shine=50):
    """Draw a cube with specified material properties"""
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [ambX, ambY, ambZ, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    
    glBegin(GL_QUADS)
    for i in range(6):
        getNormal3p(v_cube[quadIndices[i][0]][0], v_cube[quadIndices[i][0]][1], v_cube[quadIndices[i][0]][2],
                   v_cube[quadIndices[i][1]][0], v_cube[quadIndices[i][1]][1], v_cube[quadIndices[i][1]][2],
                   v_cube[quadIndices[i][2]][0], v_cube[quadIndices[i][2]][1], v_cube[quadIndices[i][2]][2])
        glVertex3fv(v_cube[quadIndices[i][0]])
        glVertex3fv(v_cube[quadIndices[i][1]])
        glVertex3fv(v_cube[quadIndices[i][2]])
        glVertex3fv(v_cube[quadIndices[i][3]])
    glEnd()

def drawSphere(difX, difY, difZ, ambX, ambY, ambZ, shine=90):
    """Draw a sphere with specified material properties"""
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [ambX, ambY, ambZ, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    
    quad = gluNewQuadric()
    gluSphere(quad, 1.0, 16, 16)

def loadTexture(filename, texture_id):
    """Simple texture loading function"""
    # For now, we'll create a simple colored texture
    # In a real implementation, you would load actual image files
    texture_data = []
    for i in range(64 * 64):  # 64x64 texture
        texture_data.extend([255, 255, 255])  # White texture
    
    glGenTextures(1, texture_ids)
    glBindTexture(GL_TEXTURE_2D, texture_ids[texture_id])
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, 64, 64, 0, GL_RGB, GL_UNSIGNED_BYTE, texture_data)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)

def loadTextures():
    """Load all textures"""
    # Initialize texture IDs
    for i in range(40):
        texture_ids[i] = i + 1
    
    # Load textures (simplified version)
    for i in range(40):
        loadTexture(f"texture_{i}.bmp", i)

def drawTorus(difX, difY, difZ, ambX, ambY, ambZ, innerRadius, outerRadius, nsides, rings, shine=90):
    """Draw a torus with specified material properties"""
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [ambX, ambY, ambZ, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    
    # Draw torus using multiple rings
    quad = gluNewQuadric()
    for i in range(rings):
        angle = 2 * PI * i / rings
        next_angle = 2 * PI * (i + 1) / rings
        
        glBegin(GL_QUAD_STRIP)
        for j in range(nsides + 1):
            u = 2 * PI * j / nsides
            x = (outerRadius + innerRadius * math.cos(u)) * math.cos(angle)
            y = (outerRadius + innerRadius * math.cos(u)) * math.sin(angle)
            z = innerRadius * math.sin(u)
            
            next_x = (outerRadius + innerRadius * math.cos(u)) * math.cos(next_angle)
            next_y = (outerRadius + innerRadius * math.cos(u)) * math.sin(next_angle)
            next_z = innerRadius * math.sin(u)
            
            glVertex3f(x, y, z)
            glVertex3f(next_x, next_y, next_z)
        glEnd()

def drawCylinder(difX, difY, difZ, ambX, ambY, ambZ, shine=90):
    """Draw a cylinder with specified material properties"""
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [ambX, ambY, ambZ, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    
    quad = gluNewQuadric()
    gluCylinder(quad, 1.5, 1.5, 19, 32, 32)

def drawBox():
    """Draw a textured box"""
    materialProperty()
    glBegin(GL_QUADS)
    for i in range(6):
        getNormal3p(v_box[BoxquadIndices[i][0]][0], v_box[BoxquadIndices[i][0]][1], v_box[BoxquadIndices[i][0]][2],
                   v_box[BoxquadIndices[i][1]][0], v_box[BoxquadIndices[i][1]][1], v_box[BoxquadIndices[i][1]][2],
                   v_box[BoxquadIndices[i][2]][0], v_box[BoxquadIndices[i][2]][1], v_box[BoxquadIndices[i][2]][2])
        
        glVertex3fv(v_box[BoxquadIndices[i][0]])
        glTexCoord2f(1, 1)
        glVertex3fv(v_box[BoxquadIndices[i][1]])
        glTexCoord2f(1, 0)
        glVertex3fv(v_box[BoxquadIndices[i][2]])
        glTexCoord2f(0, 0)
        glVertex3fv(v_box[BoxquadIndices[i][3]])
        glTexCoord2f(0, 1)
    glEnd()

def drawpyramid(difX, difY, difZ, ambX, ambY, ambZ, shine):
    """Draw a pyramid with specified material properties"""
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [ambX, ambY, ambZ, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    
    glBegin(GL_TRIANGLES)
    for i in range(4):
        getNormal3p(v_pyramid[p_Indices[i][0]][0], v_pyramid[p_Indices[i][0]][1], v_pyramid[p_Indices[i][0]][2],
                   v_pyramid[p_Indices[i][1]][0], v_pyramid[p_Indices[i][1]][1], v_pyramid[p_Indices[i][1]][2],
                   v_pyramid[p_Indices[i][2]][0], v_pyramid[p_Indices[i][2]][1], v_pyramid[p_Indices[i][2]][2])
        glVertex3fv(v_pyramid[p_Indices[i][0]])
        glVertex3fv(v_pyramid[p_Indices[i][1]])
        glVertex3fv(v_pyramid[p_Indices[i][2]])
    glEnd()
    
    glBegin(GL_QUADS)
    for i in range(1):
        getNormal3p(v_pyramid[PquadIndices[i][0]][0], v_pyramid[PquadIndices[i][0]][1], v_pyramid[PquadIndices[i][0]][2],
                   v_pyramid[PquadIndices[i][1]][0], v_pyramid[PquadIndices[i][1]][1], v_pyramid[PquadIndices[i][1]][2],
                   v_pyramid[PquadIndices[i][2]][0], v_pyramid[PquadIndices[i][2]][1], v_pyramid[PquadIndices[i][2]][2])
        glVertex3fv(v_pyramid[PquadIndices[i][0]])
        glVertex3fv(v_pyramid[PquadIndices[i][1]])
        glVertex3fv(v_pyramid[PquadIndices[i][2]])
        glVertex3fv(v_pyramid[PquadIndices[i][3]])
    glEnd()

def drawTrapezoid(difX, difY, difZ, ambX, ambY, ambZ, shine=50):
    """Draw a trapezoid with specified material properties"""
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [ambX, ambY, ambZ, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    
    glBegin(GL_QUADS)
    for i in range(6):
        getNormal3p(v_trapezoid[TquadIndices[i][0]][0], v_trapezoid[TquadIndices[i][0]][1], v_trapezoid[TquadIndices[i][0]][2],
                   v_trapezoid[TquadIndices[i][1]][0], v_trapezoid[TquadIndices[i][1]][1], v_trapezoid[TquadIndices[i][1]][2],
                   v_trapezoid[TquadIndices[i][2]][0], v_trapezoid[TquadIndices[i][2]][1], v_trapezoid[TquadIndices[i][2]][2])
        
        glVertex3fv(v_trapezoid[TquadIndices[i][0]])
        glVertex3fv(v_trapezoid[TquadIndices[i][1]])
        glVertex3fv(v_trapezoid[TquadIndices[i][2]])
        glVertex3fv(v_trapezoid[TquadIndices[i][3]])
    glEnd()

def light():
    """Set up lighting"""
    no_light = [0.0, 0.0, 0.0, 1.0]
    light_ambient = [1.0, 1.0, 1.0, 1.0]
    light_diffuse = [1.0, 1.0, 1.0, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    light_position = [20.0, 50.0, 0.0, 1.0]
    
    glLightfv(GL_LIGHT0, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT0, GL_SPECULAR, light_specular)
    glLightfv(GL_LIGHT0, GL_POSITION, light_position)

def sky(x, y, z, width, height, length):
    """Draw the skybox"""
    materialProperty()
    glDisable(GL_DEPTH_TEST)
    x = x - width / 2
    y = y - height / 2
    z = z - length / 2
    
    # Front
    glEnable(GL_TEXTURE_2D)
    if day:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(8, 0))
    else:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(28, 0))
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x + width, y, z)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x + width, y, z + length)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x + width, y + height, z + length)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x + width, y + height, z)
    glEnd()
    
    # Up
    if day:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(27, 0))
    else:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(28, 0))
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x + width, y + height, z)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x + width, y + height, z + length)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x, y + height, z + length)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x, y + height, z)
    glEnd()
    
    # Back
    if day:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(9, 0))
    else:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(28, 0))
    
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x, y + height, z)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x, y + height, z + length)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x, y, z + length)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x, y, z)
    glEnd()
    
    # Right
    if day:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(10, 0))
    else:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(28, 0))
    
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x + width, y, z)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x + width, y + height, z)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x, y + height, z)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x, y, z)
    glEnd()
    
    # Left
    if day:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(11, 0))
    else:
        glBindTexture(GL_TEXTURE_2D, texture_ids.get(28, 0))
    
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x, y, z + length)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x, y + height, z + length)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x + width, y + height, z + length)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x + width, y, z + length)
    glEnd()
    
    glDisable(GL_TEXTURE_2D)

def ground():
    """Draw the ground"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture_ids.get(14, 0))
    glPushMatrix()
    materialProperty()
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(150, -20, 150)
    glTexCoord2f(5.0, 0.0)
    glVertex3f(150, -20, -150)
    glTexCoord2f(5.0, 5.0)
    glVertex3f(-100, -20, -100)
    glTexCoord2f(0.0, 5.0)
    glVertex3f(-100, -20, 100)
    glEnd()
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)

def ground2():
    """Draw a smaller ground section"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture_ids.get(2, 0))
    glPushMatrix()
    materialProperty()
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(10, -19.8, 10)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(10, -19.8, -10)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(-10, -19.8, -10)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(-10, -19.8, 10)
    glEnd()
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)

def ferrisWheelSeat():
    """Draw a ferris wheel seat"""
    # Seat
    glPushMatrix()
    glTranslatef(0, -0.5, 0)
    glScalef(0.5, 0.2, 1.5)
    drawCube1(0.804, 0.361, 0.361, 0.403, 0.1805, 0.1805)
    glPopMatrix()
    
    # Seat belt rod
    glPushMatrix()
    glTranslatef(1.3, 0.7, 0)
    glScalef(0.02, 0.02, 1.5)
    drawCube1(0, 0, 0, 0, 0, 0.0)
    glPopMatrix()
    
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture_ids.get(4, 0))
    
    # Back
    glPushMatrix()
    glScalef(0.2, 0.5, 1.5)
    drawBox()
    glPopMatrix()
    
    # Seat right side
    glPushMatrix()
    glScalef(0.5, 0.5, 0.02)
    drawBox()
    glPopMatrix()
    
    # Seat left side
    glPushMatrix()
    glTranslatef(0, 0, 4.445)
    glScalef(0.5, 0.5, 0.02)
    drawBox()
    glPopMatrix()
    
    # Bottom bent part
    glPushMatrix()
    glTranslatef(1.48, -0.5, 0)
    glRotatef(-45, 0, 0, 1)
    glScalef(0.15, 0.02, 1.5)
    drawBox()
    glPopMatrix()
    
    # Bottom straight part
    glPushMatrix()
    glTranslatef(1.8, -0.8, 0)
    glScalef(0.16, 0.02, 1.5)
    drawBox()
    glPopMatrix()
    
    # Bottom farthest part
    glPushMatrix()
    glTranslatef(2.25, -0.8, 0)
    glScalef(0.02, 0.1, 1.5)
    drawBox()
    glPopMatrix()
    
    glDisable(GL_TEXTURE_2D)

def wheel():
    """Draw the ferris wheel structure"""
    glPushMatrix()
    glScalef(1, 1, 2)
    drawSphere(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    glPushMatrix()
    drawTorus(1, 1, 0.3, 0.5, 0.5, 0.15, 0.5, 10.0, 32, 64)
    glPopMatrix()
    
    # The big lines
    for i in range(0, 180, 30):
        glPushMatrix()
        glRotatef(i, 0, 0, 1)
        glScalef(6.6, 0.1, 0.5)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.867, 0.627, 0.867, 0.4335, 0.3135, 0.4335, 100)
        glPopMatrix()

def bulbsOnFerrisWheel():
    """Draw bulbs on the ferris wheel"""
    for i in range(0, 361, 45):
        glPushMatrix()
        glRotatef(i, 0, 0, 1)
        glTranslatef(10, 0, 0)
        glScalef(0.5, 0.5, 0.5)
        drawSphere(1, 1, 1, 0.5, 0.5, 0.5)
        glPopMatrix()
    
    for i in range(15, 361, 45):
        glPushMatrix()
        glRotatef(i, 0, 0, 1)
        glTranslatef(10, 0, 0)
        glScalef(0.5, 0.5, 0.5)
        drawSphere(1, 0, 0, 0.5, 0, 0)
        glPopMatrix()
    
    for i in range(30, 361, 45):
        glPushMatrix()
        glRotatef(i, 0, 0, 1)
        glTranslatef(10, 0, 0)
        glScalef(0.5, 0.5, 0.5)
        drawSphere(0, 0, 1, 0, 0, 0.5)
        glPopMatrix()

def ferrisWheel():
    """Draw the complete ferris wheel ride"""
    # Right stand on the back
    glPushMatrix()
    glTranslatef(-0.2, 0, -1)
    glRotatef(-75, 0, 0, 1)
    glScalef(7, 0.28, 0.1)
    drawCube1(0.545, 0.000, 0.545, 0.2725, 0.0, 0.2725)
    glPopMatrix()
    
    # Left stand on the back
    glPushMatrix()
    glTranslatef(-0.6, 0, -1)
    glRotatef(-105, 0, 0, 1)
    glScalef(7, 0.28, 0.1)
    drawCube1(0.545, 0.000, 0.545, 0.2725, 0.0, 0.2725)
    glPopMatrix()
    
    # Right stand on the front
    glPushMatrix()
    glTranslatef(-0.2, 0, 6)
    glRotatef(-75, 0, 0, 1)
    glScalef(7, 0.28, 0.1)
    drawCube1(0.545, 0.000, 0.545, 0.2725, 0.0, 0.2725)
    glPopMatrix()
    
    # Left stand on the front
    glPushMatrix()
    glTranslatef(-0.6, 0, 6)
    glRotatef(-105, 0, 0, 1)
    glScalef(7, 0.28, 0.1)
    drawCube1(0.545, 0.000, 0.545, 0.2725, 0.0, 0.2725)
    glPopMatrix()
    
    # Base stand
    glPushMatrix()
    glTranslatef(0, -19.5, 2.5)
    glScalef(4, 0.5, 3)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.545, 0.271, 0.075, 0.2725, 0.1355, 0.0375)
    glPopMatrix()
    
    # Fence in the front
    for j in range(-9, 20, 2):
        glPushMatrix()
        glTranslatef(j, -19.5, 11)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(j, -16.1, 11)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    # The horizontal lines of the front fence
    glPushMatrix()
    glTranslatef(4, -17, 11)
    glScalef(10, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(4, -18, 11)
    glScalef(10, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(4, -19, 11)
    glScalef(10, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Gate
    glPushMatrix()
    glTranslatef(-15, -20, 11)
    glRotatef(-alpha, 0, 1, 0)
    for j in range(0, 5, 2):
        glPushMatrix()
        glTranslatef(j, 0, 0)
        glScalef(0.1, 1.5, 0.1)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(j, 4.4, 0.2)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    for j in range(1, 4):
        glPushMatrix()
        glTranslatef(0, j, 0)
        glScalef(1.5, 0.05, 0.1)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
    glPopMatrix()
    
    # Rotating part
    glPushMatrix()
    glRotatef(-theta, 0, 0, 1)
    glScalef(1.5, 1.5, 1)
    wheel()
    glPushMatrix()
    glTranslatef(0, 0, 5)
    wheel()
    glPopMatrix()
    
    # Bulbs
    glPushMatrix()
    glTranslatef(0, 0, 5.5)
    bulbsOnFerrisWheel()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 0, -0.5)
    bulbsOnFerrisWheel()
    glPopMatrix()
    
    # The middle line between two spheres
    glPushMatrix()
    glScalef(0.1, 0.05, 1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # The smaller lines in between
    for j in range(0, 361, 30):
        glPushMatrix()
        glRotatef(j, 0, 0, 1)
        for i in range(1, 8):
            glPushMatrix()
            glTranslatef(i, 0, 0)
            glScalef(0.1, 0.05, 1.5)
            drawCube1(0.780, 0.082, 0.522, 0.39, 0.041, 0.261)
            glPopMatrix()
        glPopMatrix()
    
    # The seats
    for i in range(0, 360, 30):
        glPushMatrix()
        glRotatef(i, 0, 0, 1)
        glTranslatef(10, 0, 0.9)
        glRotatef(-i, 0, 0, 1)
        glRotatef(theta, 0, 0, 1)
        glScalef(1, 1, 0.8)
        ferrisWheelSeat()
        glPopMatrix()
    
    glPopMatrix()
    
    # Ground
    glPushMatrix()
    glTranslatef(2, 0, 0)
    glScalef(2, 1, 1.5)
    ground2()
    glPopMatrix()

def rings():
    """Draw rings for the orbiter"""
    for i in range(-3, -18, -1):
        glPushMatrix()
        glTranslatef(0, i, 0)
        glRotatef(90, 1, 0, 0)
        glScalef(0.2, 0.2, 0.2)
        drawTorus(1, 0, 0, 0.5, 0, 0, 1.5, 7.5, 32, 64)
        glPopMatrix()
    
    for i in range(-3, -18, -1):
        glPushMatrix()
        glTranslatef(0, i, 0)
        glRotatef(90, 1, 0, 0)
        glScalef(0.2, 0.2, 0.2)
        drawTorus(1, 1, 1, 0.5, 0.5, 0.5, 1.5, 7.5, 32, 64)
        glPopMatrix()

def orbiter():
    """Draw the orbiter ride"""
    glPushMatrix()
    glScalef(2, 1, 2)
    ground2()
    glPopMatrix()
    
    # Draw rings
    rings()
    
    # The sphere
    glPushMatrix()
    glTranslatef(0, -1, 0)
    glScalef(2.5, 2.5, 2.5)
    drawSphere(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    # Translating the rotating part down
    glPushMatrix()
    glTranslatef(0, -5, 0)
    
    # Rotating part
    glPushMatrix()
    glRotatef(orbiterTheta, 0, 1, 0)
    # Seat
    for i in range(0, 361, 45):
        glPushMatrix()
        glRotatef(i, 0, 1, 0)
        
        glPushMatrix()
        glRotatef(orbiterAlpha, 0, 0, 1)
        glRotatef(0, 0, 1, 0)
        glTranslatef(15, 0, -2)
        glRotatef(-0, 0, 1, 0)
        glRotatef(-orbiterAlpha, 0, 0, 1)
        ferrisWheelSeat()
        glPopMatrix()
        
        glPushMatrix()
        glRotatef(orbiterAlpha, 0, 0, 1)
        glScalef(5.1, 0.2, 0.2)
        drawCube1(0, 0, 1, 0, 0, 0.5)
        glPopMatrix()
        
        glPopMatrix()
    
    glPopMatrix()
    glPopMatrix()

def complexOrbiterUnit():
    """Draw a unit of the complex orbiter"""
    glPushMatrix()
    drawSphere(0, 0, 1, 0, 0, 0.5)
    glPopMatrix()
    
    glPushMatrix()
    glRotatef(cmOrbiterTheta, 0, 1, 0)
    
    j = 0
    for i in range(0, 360, 90):
        glPushMatrix()
        glRotatef(i, 0, 1, 0)
        
        glPushMatrix()
        glRotatef(-45, 0, 0, 1)
        glTranslatef(4, 0, -2.4)
        glRotatef(45, 0, 0, 1)
        ferrisWheelSeat()
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(0, 0, -0.5)
        glRotatef(-45, 0, 0, 1)
        glScalef(1.6, 0.2, 0.2)
        drawCube1(colors[j][0], colors[j][1], colors[j][2], colors[j][3], colors[j][4], colors[j][5])
        glPopMatrix()
        
        glPopMatrix()
        j += 1
    glPopMatrix()

def complexOrbiter():
    """Draw the complex orbiter ride"""
    glPushMatrix()
    glScalef(2, 1, 2)
    ground2()
    glPopMatrix()
    
    # The sphere
    glPushMatrix()
    glTranslatef(0, -1, 0)
    glScalef(2, 2, 2)
    drawSphere(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    # The cylinder stand
    glPushMatrix()
    glRotatef(90, 1, 0, 0)
    drawCylinder(0, 1, 0, 0, 0.5, 0.5)
    glPopMatrix()
    
    # The ride
    glPushMatrix()
    glRotatef(cmOrbiterAlpha, 0, 1, 0)
    
    for i in range(0, 360, 72):
        glPushMatrix()
        glRotatef(i, 0, 1, 0)
        
        glPushMatrix()
        glTranslatef(0, 0, -0.5)
        glRotatef(-45, 0, 0, 1)
        glScalef(5.8, 0.2, 0.2)
        drawCube1(1, 0, 0, 0.5, 0, 0)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(12, -12, 0)
        complexOrbiterUnit()
        glPopMatrix()
        
        glPopMatrix()
    
    glPopMatrix()

def skyDrop():
    """Draw the sky drop ride"""
    for i in range(0, 6, 5):
        glPushMatrix()
        glTranslatef(i, 0, 0)
        glScalef(0.2, 30, 0.2)
        drawCube1(0, 0, 1, 0, 0, 0.5)
        glPopMatrix()
    
    for i in range(0, 6, 5):
        glPushMatrix()
        glTranslatef(i, 0, -5)
        glScalef(0.2, 30, 0.2)
        drawCube1(0, 0, 1, 0, 0, 0.5)
        glPopMatrix()
    
    # Sky drop structure
    for i in range(0, 91, 3):
        glPushMatrix()
        glTranslatef(0, i, 0)
        glScalef(0.1, 0.1, -1.5)
        drawCube1(1, 0, 0, 0.5, 0, 0)
        glPopMatrix()
    
    for i in range(0, 88, 3):
        glPushMatrix()
        glTranslatef(0, i, 0)
        glRotatef(32, 1, 0, 0)
        glScalef(0.1, 0.1, -1.8)
        drawCube1(1, 0, 0, 0.5, 0, 0)
        glPopMatrix()
    
    for i in range(3, 91, 3):
        glPushMatrix()
        glTranslatef(0, i, 0)
        glRotatef(-32, 1, 0, 0)
        glScalef(0.1, 0.1, -1.8)
        drawCube1(1, 0, 0, 0.5, 0, 0)
        glPopMatrix()
    
    # Sky drop seat
    glPushMatrix()
    glTranslatef(0, skyDropPos, 0)
    skyDropSeat()
    glPopMatrix()
    
    # Ground
    glPushMatrix()
    glTranslatef(3, 20, 0)
    ground2()
    glPopMatrix()

def skyDropSeat():
    """Draw the sky drop seat"""
    glPushMatrix()
    glTranslatef(-6, 3.2, 1)
    
    glPushMatrix()
    glScalef(6, 1.8, 0.2)
    drawCube1(1, 1, 0, 0.5, 0.5, 0)
    glPopMatrix()
    
    glPushMatrix()
    glScalef(6, 0.2, 1.2)
    drawCube1(1, 1, 0, 0.5, 0.5, 0.5)
    glPopMatrix()
    
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-0.5, 2, 0)
    glScalef(2.2, 0.4, 0.5)
    drawCube1(1, 0, 1, 0.5, 0.5, 0.5)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-0.5, 0.5, 0)
    glScalef(0.3, 3, 0.5)
    drawCube1(0, 0, 1, 0, 0.5, 0.5)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5.2, 0.5, 0)
    glScalef(0.3, 3, 0.5)
    drawCube1(0, 0, 1, 0, 0.5, 0.5)
    glPopMatrix()

def pirateBoat():
    """Draw the pirate boat ride"""
    glPushMatrix()
    glTranslatef(1, 0, 0)
    glScalef(1.3, 1, 1.3)
    ground2()
    glPopMatrix()
    
    # Base stand
    glPushMatrix()
    glTranslatef(0.5, -19.5, 0)
    glScalef(6, 0.5, 4)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.545, 0.271, 0.075, 0.2725, 0.1355, 0.0375)
    glPopMatrix()
    
    # Translate down
    glPushMatrix()
    glTranslatef(0, -5.5, 0)
    
    glPushMatrix()
    glTranslatef(0, 0, -4)
    glScalef(0.2, 0.2, 0.5)
    drawCylinder(1, 0, 0, 0.5, 0, 0.5)
    glPopMatrix()
    
    # Boat body
    glPushMatrix()
    glRotatef(pirateBoatTheta, 0, 0, 1)
    glTranslatef(1.5, -12, 0)
    boatBody()
    glPopMatrix()
    
    glPopMatrix()

def boatBody():
    """Draw the boat body"""
    glPushMatrix()
    glTranslatef(-1.3, 0, 0)
    glScalef(3.7, 0.1, 1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.412, 0.412, 0.412, 0.0, 0.0, 0.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 1.5, 1.5)
    glScalef(5.5, 1, 0.1)
    glRotatef(180, 0, 0, 1)
    glTranslatef(-1.25, -1.5, -1.25)
    drawTrapezoid(0.412, 0.412, 0.412, 0.0, 0.0, 0.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 1.5, -1.5)
    glScalef(5.5, 1, 0.1)
    glRotatef(180, 0, 0, 1)
    glTranslatef(-1.25, -1.5, -1.25)
    drawTrapezoid(0.412, 0.412, 0.412, 0.0, 0.0, 0.0)
    glPopMatrix()

def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    """Draw text on screen"""
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800)
    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def keyboardListener(key, x, y):
    """Handle keyboard input"""
    global eyeX, eyeY, eyeZ, refX, refY, refZ
    global fanSwitch, orbiterFlag, skyDropFlag, cmOrbiterFlag, pirateBoatFlag
    global switchOne, switchTwo, switchThree, switchFour, show, door1, day
    global yf, xf, yflag, xflag
    
    if key == b'w':
        eyeY += 1.0
    elif key == b's':
        eyeY -= 1.0
    elif key == b'a':
        eyeX -= 1.0
    elif key == b'd':
        eyeX += 1.0
    elif key == b'o':
        eyeZ += 1
    elif key == b'i':
        eyeZ -= 1
    elif key == b'q':
        eyeX, eyeY, eyeZ = 0.0, 2.0, 30.0
        refX, refY, refZ = 0.0, 0.0, 0.0
    elif key == b'j':
        refY += 1.0
    elif key == b'n':
        refY -= 1.0
    elif key == b'b':
        refX -= 1.0
    elif key == b'm':
        refX += 1.0
    elif key == b'k':
        refZ += 1
    elif key == b'l':
        refZ -= 1
    elif key == b'1':
        orbiterFlag = not orbiterFlag
    elif key == b'2':
        fanSwitch = not fanSwitch
    elif key == b'3':
        skyDropFlag = not skyDropFlag
    elif key == b'4':
        cmOrbiterFlag = not cmOrbiterFlag
    elif key == b'5':
        pirateBoatFlag = not pirateBoatFlag
    elif key == b'6':
        switchOne = not switchOne
        if switchOne:
            glEnable(GL_LIGHT1)
        else:
            glDisable(GL_LIGHT1)
    elif key == b'7':
        switchTwo = not switchTwo
        if switchTwo:
            glEnable(GL_LIGHT2)
        else:
            glDisable(GL_LIGHT2)
    elif key == b'8':
        switchThree = not switchThree
        if switchThree:
            glEnable(GL_LIGHT3)
        else:
            glDisable(GL_LIGHT3)
    elif key == b'9':
        switchFour = not switchFour
        if switchFour:
            glEnable(GL_LIGHT4)
        else:
            glDisable(GL_LIGHT4)
    elif key == b'z':
        show = not show
    elif key == b'g':
        door1 = not door1
    elif key == b'0':
        day = not day
        if day:
            glEnable(GL_LIGHT0)
        else:
            glDisable(GL_LIGHT0)
    elif key == b'\x1b':  # Escape key
        exit(1)

def specialKeyListener(key, x, y):
    """Handle special key input"""
    pass

def mouseListener(button, state, x, y):
    """Handle mouse input"""
    pass

def setupCamera():
    """Set up the camera"""
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, 1, 1, 300)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(eyeX, eyeY, eyeZ, refX, refY, refZ, 0, 1, 0)

def animate():
    """Animation function"""
    global skyDropPos, upFlag, downFlag1, downFlag2, downFlag3
    global cmOrbiterTheta, cmOrbiterAlpha
    global pirateBoatTheta, pirateBoatCheck
    global theta, orbiterTheta, orbiterAlpha, alpha, yf, xf, yflag, xflag
    
    # Sky drop animation
    if skyDropFlag:
        if upFlag:
            skyDropPos += 0.5
            if skyDropPos >= 80:
                upFlag = False
        else:
            if downFlag1 and not downFlag2 and not downFlag3:
                skyDropPos -= 2
                if skyDropPos <= 5:
                    upFlag = True
                    downFlag1 = False
                    downFlag2 = True
                    downFlag3 = False
            elif not downFlag1 and downFlag2 and not downFlag3:
                skyDropPos -= 3
                if skyDropPos <= 45:
                    upFlag = True
                    downFlag1 = False
                    downFlag2 = False
                    downFlag3 = True
            elif not downFlag1 and not downFlag2 and downFlag3:
                skyDropPos -= 4
                if skyDropPos <= 15:
                    upFlag = True
                    downFlag1 = True
                    downFlag2 = False
                    downFlag3 = False
    else:
        skyDropPos -= 2
        if skyDropPos <= 2:
            skyDropPos = 2
    
    # Complex orbiter animation
    if cmOrbiterFlag:
        cmOrbiterTheta += 10
        cmOrbiterAlpha += 1
    
    # Pirate boat animation
    if pirateBoatFlag:
        if pirateBoatCheck:
            pirateBoatTheta += 2
            if pirateBoatTheta == 60:
                pirateBoatCheck = False
        else:
            pirateBoatTheta -= 2
            if pirateBoatTheta == -70:
                pirateBoatCheck = True
    else:
        if pirateBoatTheta < 0:
            pirateBoatTheta += 1
            if pirateBoatTheta == 0:
                pirateBoatTheta = 0
        elif pirateBoatTheta > 0:
            pirateBoatTheta -= 1
            if pirateBoatTheta == 0:
                pirateBoatTheta = 0
    
    # Ferris wheel animation
    if fanSwitch:
        theta += 2
        if theta > 360.0:
            theta -= 360.0 * (theta // 360.0)
    
    # Orbiter animation
    if orbiterFlag:
        orbiterTheta += 3
        if orbiterTheta > 360.0:
            orbiterTheta -= 360.0 * (orbiterTheta // 360.0)
        orbiterAlpha += 2
        if orbiterAlpha >= 45:
            orbiterAlpha = 45
    else:
        orbiterAlpha -= 1
        if orbiterAlpha <= -45:
            orbiterAlpha = -45
        orbiterTheta += 3
        if orbiterAlpha == -45:
            orbiterTheta = 0
    
    # Door animation
    if door1:
        alpha += 10
        if alpha > 90:
            alpha = 90
    else:
        alpha -= 10
        if alpha < 0:
            alpha = 0
    
    # Flag animation
    if yflag:
        yf += 0.1
        if yf >= 2:
            yflag = False
    else:
        yf -= 0.1
        if yf <= -2:
            yflag = True
    
    if xflag:
        xf += 0.1
        if xf >= 0.6:
            xflag = False
    else:
        xf -= 0.1
        if xf <= -0.6:
            xflag = True
    
    glutPostRedisplay()

def showScreen():
    """Main display function"""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 1000, 800)
    
    setupCamera()
    
    glEnable(GL_LIGHTING)
    
    # Draw sky
    glPushMatrix()
    sky(eyeX + (0.05 * refX), eyeY + (0.05 * refY), eyeZ + (0.05 * refZ), 250, 250, 250)
    glPopMatrix()
    
    glEnable(GL_DEPTH_TEST)
    
    # Set up spotlights
    spotLight1()
    spotLight2()
    spotLight3()
    spotLight4()
    
    # Draw ground and environment
    ground()
    
    # Draw rides
    glPushMatrix()
    glTranslatef(65, 0, -30)
    ferrisWheel()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(75, 0, 20)
    orbiter()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-50, 0, -30)
    complexOrbiter()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-50, 0, 10)
    pirateBoat()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-20, -20, -40)
    skyDrop()
    glPopMatrix()
    
    glDisable(GL_LIGHTING)
    
    # Draw UI text
    draw_text(10, 770, "Amusement Park - Use WASD to move camera, 1-5 for rides")
    draw_text(10, 740, f"Ferris Wheel: {'ON' if fanSwitch else 'OFF'}")
    draw_text(10, 710, f"Orbiter: {'ON' if orbiterFlag else 'OFF'}")
    draw_text(10, 680, f"Sky Drop: {'ON' if skyDropFlag else 'OFF'}")
    
    glutSwapBuffers()

def spotLight1():
    """Set up spotlight 1"""
    glPushMatrix()
    no_light = [0.0, 0.0, 0.0, 1.0]
    light_ambient = [0.5, 0.5, 0.5, 1.0]
    light_diffuse = [1.0, 1.0, 1.0, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    light_position = [-5.0, 30, 0.0, 1.0]
    
    glLightfv(GL_LIGHT1, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT1, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT1, GL_SPECULAR, light_specular)
    glLightfv(GL_LIGHT1, GL_POSITION, light_position)
    
    spot_direction = [-0.5, -1, 0]
    glLightfv(GL_LIGHT1, GL_SPOT_DIRECTION, spot_direction)
    glLightf(GL_LIGHT1, GL_SPOT_CUTOFF, 70.0)
    glPopMatrix()

def spotLight2():
    """Set up spotlight 2"""
    glPushMatrix()
    no_light = [0.0, 0.0, 0.0, 1.0]
    light_ambient = [0.5, 0.5, 0.5, 1.0]
    light_diffuse = [1.0, 1.0, 1.0, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    light_position = [25.0, 30, 0.0, 1.0]
    
    glLightfv(GL_LIGHT2, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT2, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT2, GL_SPECULAR, light_specular)
    glLightfv(GL_LIGHT2, GL_POSITION, light_position)
    
    spot_direction = [1, -1, 0.5]
    glLightfv(GL_LIGHT2, GL_SPOT_DIRECTION, spot_direction)
    glLightf(GL_LIGHT2, GL_SPOT_CUTOFF, 70.0)
    glPopMatrix()

def spotLight3():
    """Set up spotlight 3"""
    glPushMatrix()
    no_light = [0.0, 0.0, 0.0, 1.0]
    light_ambient = [0.5, 0.5, 0.5, 1.0]
    light_diffuse = [1.0, 1.0, 1.0, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    light_position = [25.0, 30, 10.0, 1.0]
    
    glLightfv(GL_LIGHT3, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT3, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT3, GL_SPECULAR, light_specular)
    glLightfv(GL_LIGHT3, GL_POSITION, light_position)
    
    spot_direction = [1, -1, 0]
    glLightfv(GL_LIGHT3, GL_SPOT_DIRECTION, spot_direction)
    glLightf(GL_LIGHT3, GL_SPOT_CUTOFF, 60.0)
    glPopMatrix()

def spotLight4():
    """Set up spotlight 4"""
    glPushMatrix()
    no_light = [0.0, 0.0, 0.0, 1.0]
    light_ambient = [0.5, 0.5, 0.5, 1.0]
    light_diffuse = [1.0, 1.0, 1.0, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    light_position = [-20.0, 30, 10.0, 1.0]
    
    glLightfv(GL_LIGHT4, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT4, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT4, GL_SPECULAR, light_specular)
    glLightfv(GL_LIGHT4, GL_POSITION, light_position)
    
    spot_direction = [-0.5, -1, 0]
    glLightfv(GL_LIGHT4, GL_SPOT_DIRECTION, spot_direction)
    glLightf(GL_LIGHT4, GL_SPOT_CUTOFF, 60.0)
    glPopMatrix()

def main():
    """Main function"""
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1000, 800)
    glutInitWindowPosition(0, 0)
    wind = glutCreateWindow(b"3D Amusement Park")
    
    glShadeModel(GL_SMOOTH)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_NORMALIZE)
    light()
    
    # Load textures
    loadTextures()
    
    print("Controls:")
    print("WASD: Move camera")
    print("IJKL: Move reference point")
    print("O/I: Zoom out/in")
    print("Q: Reset to default position")
    print("1-5: Control rides")
    print("6-9: Control spotlights")
    print("0: Toggle day/night")
    print("Z: Show control points")
    print("G: Toggle gates")
    
    glutDisplayFunc(showScreen)
    glutKeyboardFunc(keyboardListener)
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(animate)
    
    glutMainLoop()

if __name__ == "__main__":
    main()