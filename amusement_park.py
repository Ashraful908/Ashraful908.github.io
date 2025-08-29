from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
from PIL import Image
import numpy as np

# Camera-related variables
eyeX, eyeY, eyeZ = -10, 5.0, 100
refX, refY, refZ = 0, 0, 0
Txval, Tyval, Tzval = 0, 0, 0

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

# Flags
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
ID2 = [None] * 40

# Vertex data for cube
v_cube = [
    [0.0, 0.0, 0.0],
    [0.0, 0.0, 3.0],
    [3.0, 0.0, 3.0],
    [3.0, 0.0, 0.0],
    [0.0, 3.0, 0.0],
    [0.0, 3.0, 3.0],
    [3.0, 3.0, 3.0],
    [3.0, 3.0, 0.0]
]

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
    [0.0, 0.0, 0.0],
    [3.0, 0.0, 0.0],
    [0.0, 0.0, 3.0],
    [3.0, 0.0, 3.0],
    [0.0, 3.0, 0.0],
    [3.0, 3.0, 0.0],
    [0.0, 3.0, 3.0],
    [3.0, 3.0, 3.0]
]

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

p_Indices = [
    [4, 1, 2],
    [4, 2, 3],
    [4, 3, 0],
    [4, 0, 1]
]

PquadIndices = [[0, 3, 2, 1]]

# Trapezoid vertices
v_trapezoid = [
    [0.0, 0.0, 0.0],
    [0.0, 0.0, 3.0],
    [3.0, 0.0, 3.0],
    [3.0, 0.0, 0.0],
    [0.5, 3.0, 0.5],
    [0.5, 3.0, 2.5],
    [2.5, 3.0, 2.5],
    [2.5, 3.0, 0.5]
]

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


def LoadTexture2(filename, num):
    """Load texture from file"""
    global ID2
    try:
        image = Image.open(filename)
        image = image.transpose(Image.FLIP_TOP_BOTTOM)
        
        ix = image.size[0]
        iy = image.size[1]
        image = image.convert("RGBA")
        image = image.tobytes("raw", "RGBA", 0, -1)
        
        ID2[num] = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, ID2[num])
        
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_MIRRORED_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_MIRRORED_REPEAT)
        
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, ix, iy, 0, GL_RGBA, GL_UNSIGNED_BYTE, image)
    except:
        print(f"Failed to load texture: {filename}")
        ID2[num] = None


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
    mat_ambient = [difX*ambfactor, difY*ambfactor, difZ*ambfactor, 1.0]
    mat_diffuse = [difX, difY, difZ, 1.0]
    mat_specular = [1.0, 1.0, 1.0, 1.0]
    mat_shininess = [shine]
    
    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialfv(GL_FRONT, GL_SHININESS, mat_shininess)
    glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)


def getNormal3p(x1, y1, z1, x2, y2, z2, x3, y3, z3):
    """Calculate normal vector for 3 points"""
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
    glutSolidSphere(1.0, 16, 16)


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
    
    glutSolidTorus(innerRadius, outerRadius, nsides, rings)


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
    
    quadratic = gluNewQuadric()
    gluCylinder(quadratic, 1.5, 1.5, 19, 32, 32)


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
    """Set up main light source"""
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
    """Draw skybox"""
    materialProperty()
    glDisable(GL_DEPTH_TEST)
    x = x - width / 2
    y = y - height / 2
    z = z - length / 2
    
    # Front
    glEnable(GL_TEXTURE_2D)
    if day:
        glBindTexture(GL_TEXTURE_2D, ID2[8])
    else:
        glBindTexture(GL_TEXTURE_2D, ID2[28])
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x+width, y, z)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x+width, y, z+length)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x+width, y+height, z+length)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x+width, y+height, z)
    glEnd()
    
    # Up
    if day:
        glBindTexture(GL_TEXTURE_2D, ID2[27])
    else:
        glBindTexture(GL_TEXTURE_2D, ID2[28])
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x+width, y+height, z)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x+width, y+height, z+length)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x, y+height, z+length)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x, y+height, z)
    glEnd()
    
    # Back
    if day:
        glBindTexture(GL_TEXTURE_2D, ID2[9])
    else:
        glBindTexture(GL_TEXTURE_2D, ID2[28])
    
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x, y+height, z)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x, y+height, z+length)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x, y, z+length)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x, y, z)
    glEnd()
    
    # Right
    if day:
        glBindTexture(GL_TEXTURE_2D, ID2[10])
    else:
        glBindTexture(GL_TEXTURE_2D, ID2[28])
    
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x+width, y, z)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x+width, y+height, z)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x, y+height, z)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x, y, z)
    glEnd()
    
    # Left
    if day:
        glBindTexture(GL_TEXTURE_2D, ID2[11])
    else:
        glBindTexture(GL_TEXTURE_2D, ID2[28])
    
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(x, y, z+length)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(x, y+height, z+length)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(x+width, y+height, z+length)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(x+width, y, z+length)
    glEnd()
    
    glDisable(GL_TEXTURE_2D)


def ground():
    """Draw the main ground"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[14])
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
    """Draw secondary ground"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[2])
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