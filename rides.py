from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
from amusement_park import *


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
    glBindTexture(GL_TEXTURE_2D, ID2[4])
    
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
    """Draw ferris wheel structure"""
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
    """Draw decorative bulbs on ferris wheel"""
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
    """Draw complete ferris wheel ride"""
    global theta, alpha
    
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
    
    # Horizontal lines of the front fence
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
    
    # Fence in the back
    for j in range(-15, 20, 2):
        glPushMatrix()
        glTranslatef(j, -19.5, -5)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(j, -16.1, -5)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    glPushMatrix()
    glTranslatef(2, -17, -5)
    glScalef(11.5, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(2, -18, -5)
    glScalef(11.5, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(2, -19, -5)
    glScalef(11.5, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Fence in the left
    for j in range(-3, 10, 2):
        glPushMatrix()
        glTranslatef(-15, -19.5, j)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(-15, -16.1, j)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-15, -17, 3)
    glScalef(0.1, 0.05, 5.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-15, -18, 3)
    glScalef(0.1, 0.05, 5.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-15, -19, 3)
    glScalef(0.1, 0.05, 5.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Fence in the right
    for j in range(-3, 10, 2):
        glPushMatrix()
        glTranslatef(19, -19.5, j)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(19, -16.1, j)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    glPushMatrix()
    glTranslatef(19, -17, 3)
    glScalef(0.1, 0.05, 5.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(19, -18, 3)
    glScalef(0.1, 0.05, 5.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(19, -19, 3)
    glScalef(0.1, 0.05, 5.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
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
    """Draw decorative rings"""
    for i in range(-18, -2):
        glPushMatrix()
        glTranslatef(0, i - 0.5, 0)
        glRotatef(90, 1, 0, 0)
        glScalef(0.2, 0.2, 0.2)
        drawTorus(1, 0, 0, 0.5, 0, 0, 1.5, 7.5, 32, 64)
        glPopMatrix()
    
    for i in range(-17, -2):
        glPushMatrix()
        glTranslatef(0, i, 0)
        glRotatef(90, 1, 0, 0)
        glScalef(0.2, 0.2, 0.2)
        drawTorus(1, 1, 1, 0.5, 0.5, 0.5, 1.5, 7.5, 32, 64)
        glPopMatrix()


def orbiter():
    """Draw orbiter ride"""
    global orbiterAlpha, orbiterTheta, alpha
    
    glPushMatrix()
    glScalef(2, 1, 2)
    ground2()
    glPopMatrix()
    
    rings()
    
    glPushMatrix()
    glTranslatef(0, -18, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 0.2)
    drawTorus(1, 1, 1, 0.5, 0.5, 0.5, 2, 8, 32, 64)
    glPopMatrix()
    
    # The 2nd torus at the bottom
    glPushMatrix()
    glTranslatef(0, -18.5, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 0.2)
    drawTorus(1, 0, 0, 0.5, 0, 0, 2, 10, 32, 64)
    glPopMatrix()
    
    # The sphere
    glPushMatrix()
    glTranslatef(0, -1, 0)
    glScalef(2.5, 2.5, 2.5)
    drawSphere(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    # Fence in the front
    for j in range(-10, 17, 2):
        glPushMatrix()
        glTranslatef(j, -19.5, 17)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(j, -16.1, 17)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    # The horizontal lines of the front fence
    glPushMatrix()
    glTranslatef(2.5, -17, 17)
    glScalef(9, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(2.5, -18, 17)
    glScalef(9, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(2.5, -19, 17)
    glScalef(9, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Gate
    glPushMatrix()
    glTranslatef(-15.5, -20, 17)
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
    
    # Fence in the back
    for j in range(-14, 17, 2):
        glPushMatrix()
        glTranslatef(j, -19.5, -17)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(j, -16.1, -17)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    # The horizontal lines of the back fence
    glPushMatrix()
    glTranslatef(0, -17, -17)
    glScalef(10.5, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, -18, -17)
    glScalef(10.5, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, -19, -17)
    glScalef(10.5, 0.05, 0.1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Fence in the right
    for j in range(-17, 16, 2):
        glPushMatrix()
        glTranslatef(16, -19.5, j)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(16, -16.1, j)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    # The horizontal lines
    glPushMatrix()
    glTranslatef(16, -17, 0)
    glScalef(0.1, 0.05, 11.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(16, -18, 0)
    glScalef(0.1, 0.05, 11.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(16, -19, 0)
    glScalef(0.1, 0.05, 11.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Fence in the left
    for j in range(-17, 18, 2):
        glPushMatrix()
        glTranslatef(-16, -19.5, j)
        glScalef(0.1, 2.5, 0.1)
        glTranslatef(-1.5, -1.5, -1.5)
        drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(-16, -16.1, j)
        glScalef(0.4, 0.4, 0.4)
        drawSphere(0.855, 0.439, 0.839, 0.4275, 0.2195, 0.4195)
        glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-16, -17, 0)
    glScalef(0.1, 0.05, 11.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-16, -18, 0)
    glScalef(0.1, 0.05, 11.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-16, -19, 0)
    glScalef(0.1, 0.05, 11.5)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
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


def boatBody():
    """Draw pirate boat body"""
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
    
    glPushMatrix()
    glTranslatef(5.5, 1.5, 0)
    glRotatef(-42, 0, 0, 1)
    glScalef(0.1, 1.3, 1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.412, 0.412, 0.412, 0.0, 0.0, 0.0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-8.1, 1.5, 0)
    glRotatef(42, 0, 0, 1)
    glScalef(0.1, 1.3, 1)
    glTranslatef(-1.5, -1.5, -1.5)
    drawCube1(0.412, 0.412, 0.412, 0.0, 0.0, 0.0)
    glPopMatrix()
    
    for i in range(-6, 3, 2):
        glPushMatrix()
        glTranslatef(i, 0, -1.5)
        glScalef(0.1, 1, 1)
        drawCube1(0.412, 0.412, 0.412, 0.0, 0.0, 0.0)
        glPopMatrix()
    
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[3])
    glPushMatrix()
    glTranslatef(-6.9, 0, 1.7)
    glScalef(3.7, 1, 0.01)
    drawBox()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-6.9, 0, -1.7)
    glScalef(3.7, 1, 0.01)
    drawBox()
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)


def pirateBoat():
    """Draw pirate boat ride"""
    global pirateBoatTheta
    
    glPushMatrix()
    glTranslatef(1, 0, 0)
    glScalef(1.3, 1, 1.3)
    ground2()
    glPopMatrix()
    
    # Base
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
    
    # Stand on the front
    glPushMatrix()
    glTranslatef(0, 0, 1.4)
    glRotatef(pirateBoatTheta, 0, 0, 1)
    drawSphere(0, 0, 1, 0, 0, 0.5)
    # Left stand
    glPushMatrix()
    glRotatef(-55, 0, 0, 1)
    glScalef(4, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Right stand
    glPushMatrix()
    glRotatef(-125, 0, 0, 1)
    glScalef(4, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    glPopMatrix()
    
    # Stand on the back
    glPushMatrix()
    glTranslatef(0, 0, -1.6)
    glRotatef(pirateBoatTheta, 0, 0, 1)
    drawSphere(0, 0, 1, 0, 0, 0.5)
    # Left stand
    glPushMatrix()
    glRotatef(-55, 0, 0, 1)
    glScalef(4, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Right stand
    glPushMatrix()
    glRotatef(-125, 0, 0, 1)
    glScalef(4, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    glPopMatrix()
    
    # Base stand at the front
    glPushMatrix()
    glTranslatef(0, 0, 5)
    drawSphere(0, 0, 1, 0, 0, 0.5)
    # Left stand
    glPushMatrix()
    glRotatef(-60, 0, 0, 1)
    glScalef(6, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Right stand
    glPushMatrix()
    glRotatef(-120, 0, 0, 1)
    glScalef(6, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.055)
    glPopMatrix()
    glPopMatrix()
    
    # Base stand at the back
    glPushMatrix()
    glTranslatef(0, 0, -5)
    drawSphere(0, 0, 1, 0, 0, 0.5)
    # Left stand
    glPushMatrix()
    glRotatef(-60, 0, 0, 1)
    glScalef(6, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    
    # Right stand
    glPushMatrix()
    glRotatef(-120, 0, 0, 1)
    glScalef(6, 0.28, 0.1)
    drawCube1(0.2, 0.1, 0.1, 0.1, 0.05, 0.05)
    glPopMatrix()
    glPopMatrix()
    
    glPopMatrix()


def complexOrbiterUnit():
    """Draw complex orbiter unit"""
    global cmOrbiterTheta
    colors = [
        [1, 0, 0, 0.5, 0, 0],      # red
        [0, 1, 0, 0, 0.5, 0],      # green
        [0, 0, 1, 0, 0, 0.5],      # blue
        [1, 1, 0, 0.5, 0.5, 0]     # yellow
    ]
    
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
    """Draw complex orbiter ride"""
    global cmOrbiterAlpha, cmOrbiterTheta
    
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


def skyDropStructure():
    """Draw sky drop structure"""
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


def skyDropSeat():
    """Draw sky drop seat"""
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
    
    for i in range(-6, 14, 2):
        glPushMatrix()
        glTranslatef(i + 0.5, 8, 1.5)
        glRotatef(25, 1, 0, 0)
        glScalef(0.1, 0.1, 0.15)
        drawCylinder(0.412, 0.412, 0.412, 0.2, 0.2, 0.2)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(i + 0.5, 6.8, 4)
        glRotatef(90, 1, 0, 0)
        glScalef(0.1, 0.1, 0.19)
        drawCylinder(0.412, 0.412, 0.412, 0.2, 0.2, 0.2)
        glPopMatrix()


def skyDropTexture():
    """Draw sky drop texture"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[12])
    glPushMatrix()
    materialProperty()
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(0, 0, 0)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(2, 0, 0)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(2, 20, 0)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(0, 20, 0)
    glEnd()
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)


def skyDropLogo():
    """Draw sky drop logo"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[13])
    glPushMatrix()
    materialProperty()
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(0, 0, 0)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(3, 0, 0)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(3, 5, 0)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(0, 5, 0)
    glEnd()
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)


def skyDrop():
    """Draw sky drop ride"""
    global skyDropPos
    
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
    
    skyDropStructure()
    
    glPushMatrix()
    glTranslatef(5, 0, 0)
    skyDropStructure()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0.7, 0, -5)
    glRotatef(-90, 0, 1, 0)
    skyDropStructure()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, skyDropPos, 0)
    skyDropSeat()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0.8, 0, 0)
    glScalef(2, 4.5, 1)
    skyDropTexture()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-0.5, 90, 1)
    glScalef(2.5, 2, 1)
    skyDropLogo()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(3, 20, 0)
    ground2()
    glPopMatrix()