from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
from amusement_park import *


def bush():
    """Draw a bush"""
    quad = gluNewQuadric()
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[24])
    
    glPushMatrix()
    gluQuadricTexture(quad, 1)
    gluSphere(quad, 1, 100, 100)
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)


def tree():
    """Draw a tree"""
    quad = gluNewQuadric()
    glEnable(GL_TEXTURE_2D)
    
    glBindTexture(GL_TEXTURE_2D, ID2[30])
    
    glPushMatrix()
    glScalef(1, 2, 1)
    gluQuadricTexture(quad, 1)
    gluSphere(quad, 4, 100, 100)
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[29])
    glPushMatrix()
    glTranslatef(0, -7, 0)
    glRotatef(90, 1, 0, 0)
    gluQuadricTexture(quad, 1)
    gluCylinder(quad, 1, 1, 10, 32, 32)
    glPopMatrix()
    glDisable(GL_TEXTURE_2D)


def chair():
    """Draw a chair"""
    # Seat part
    glPushMatrix()
    glScalef(0.5, 0.05, 0.5)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat left back
    glPushMatrix()
    glTranslatef(0, -1.5, 0)
    glScalef(0.05, 1.4, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat right back
    glPushMatrix()
    glTranslatef(1.35, -1.5, 0)
    glScalef(0.05, 1.4, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat horizontal up back
    glPushMatrix()
    glTranslatef(0, 2, 0)
    glScalef(0.5, 0.05, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat horizontal up back
    glPushMatrix()
    glTranslatef(0, 1.5, 0)
    glScalef(0.5, 0.05, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat horizontal up back
    glPushMatrix()
    glTranslatef(0, 1, 0)
    glScalef(0.5, 0.05, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat left front leg
    glPushMatrix()
    glTranslatef(0, -1.5, 1.3)
    glScalef(0.05, 0.55, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()
    
    # Seat right front leg
    glPushMatrix()
    glTranslatef(1.35, -1.5, 1.3)
    glScalef(0.05, 0.55, 0.05)
    drawCube1(0.8, 0.2, 0.4, 0.4, 0.1, 0.2)
    glPopMatrix()


def table():
    """Draw a table"""
    # Table
    glPushMatrix()
    glScalef(4, 0.3, 4)
    drawSphere(0.8, 0.4, 0.00, 0.4, 0.2, 0)
    glPopMatrix()
    
    # Stand
    glPushMatrix()
    glScalef(0.1, -1, -0.1)
    drawCube1(0, 0, 0, 0, 0, 0.5)
    glPopMatrix()
    
    # Stand bottom
    glPushMatrix()
    glTranslatef(0, -2.8, 0)
    glScalef(1, 0.2, 1)
    drawSphere(1, 0.549, 0.00, 0.5, 0.2745, 0)
    glPopMatrix()


def diningSet():
    """Draw dining set"""
    glPushMatrix()
    glTranslatef(0, -16, 0)
    table()
    glPopMatrix()
    
    for i in range(0, 361, 72):
        glPushMatrix()
        glRotatef(i, 0, 1, 0)
        glTranslatef(0, -17, -4)
        chair()
        glPopMatrix()


def quad1():
    """Draw textured quad 1"""
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(10, 4, 3)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(0, 4, 3)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(0, 0, 3)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(10, 0, 3)
    glEnd()


def quad2():
    """Draw textured quad 2"""
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(0, 8, 5)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(0, 8, 0)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(0, 0, 0)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(0, 0, 5)
    glEnd()


def icecreamParlor():
    """Draw ice cream parlor"""
    materialProperty()
    glEnable(GL_TEXTURE_2D)
    
    glBindTexture(GL_TEXTURE_2D, ID2[16])
    glPushMatrix()
    quad1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 11, -2)
    glRotatef(90, 1, 0, 0)
    glScalef(1, 1.5, 1)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[17])
    glPushMatrix()
    glTranslatef(0, 0, -5)
    glScalef(1, 2, 1)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[18])
    
    glPushMatrix()
    glTranslatef(0, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(10, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 3, -2)
    glRotatef(90, 1, 0, 0)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[5])
    glPushMatrix()
    glTranslatef(0, 6, 1)
    glScalef(1, 0.5, 1)
    quad1()
    glPopMatrix()
    
    glDisable(GL_TEXTURE_2D)


def pizzaHut():
    """Draw pizza hut"""
    materialProperty()
    glEnable(GL_TEXTURE_2D)
    
    glBindTexture(GL_TEXTURE_2D, ID2[15])
    glPushMatrix()
    quad1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 11, -2)
    glRotatef(90, 1, 0, 0)
    glScalef(1, 1.5, 1)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[22])
    glPushMatrix()
    glTranslatef(0, 0, -5)
    glScalef(1, 2, 1)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[4])
    glPushMatrix()
    glTranslatef(0, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(10, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 3, -2)
    glRotatef(90, 1, 0, 0)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[6])
    glPushMatrix()
    glTranslatef(0, 6, 1)
    glScalef(1, 0.5, 1)
    quad1()
    glPopMatrix()
    
    glDisable(GL_TEXTURE_2D)


def dunkinDonuts():
    """Draw dunkin donuts"""
    materialProperty()
    glEnable(GL_TEXTURE_2D)
    
    glBindTexture(GL_TEXTURE_2D, ID2[19])
    glPushMatrix()
    quad1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 11, -2)
    glRotatef(90, 1, 0, 0)
    glScalef(1, 1.5, 1)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[21])
    glPushMatrix()
    glTranslatef(0, 0, -5)
    glScalef(1, 2, 1)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[20])
    glPushMatrix()
    glTranslatef(0, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(10, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 3, -2)
    glRotatef(90, 1, 0, 0)
    quad1()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[7])
    glPushMatrix()
    glTranslatef(0, 6, 1)
    glScalef(1, 0.5, 1)
    quad1()
    glPopMatrix()
    
    glDisable(GL_TEXTURE_2D)


def cafeteriaFence():
    """Draw cafeteria fence"""
    for i in range(-12, 25, 4):
        glPushMatrix()
        glTranslatef(-15.5, -17, i)
        glScalef(1, 2, 1)
        bush()
        glPopMatrix()
    
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[25])
    
    glPushMatrix()
    glTranslatef(-17, -20, -16.5)
    glScalef(1, 0.5, 15)
    drawBox()
    glPopMatrix()
    
    glDisable(GL_TEXTURE_2D)


def cafeteria():
    """Draw complete cafeteria"""
    for i in range(-4, 33, 12):
        for j in range(2, 27, 12):
            glPushMatrix()
            glTranslatef(i, 10, j)
            glScalef(1, 1.5, 1)
            diningSet()
            glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5, -18, -10)
    glScalef(1.5, 2, 1)
    pizzaHut()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-12, -18, -10)
    glScalef(1.5, 2, 1)
    icecreamParlor()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(22, -18, -10)
    glScalef(1.5, 2, 1)
    dunkinDonuts()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(13, 0, 5)
    glScalef(2.9, 1, 2.4)
    ground2()
    glPopMatrix()
    
    cafeteriaFence()
    
    glPushMatrix()
    glTranslatef(58, 0, 0)
    cafeteriaFence()
    glPopMatrix()


def trees():
    """Draw trees"""
    for i in range(-40, 56, 15):
        glPushMatrix()
        glTranslatef(-70, -2, i)
        tree()
        glPopMatrix()
    
    for i in range(-40, 56, 15):
        glPushMatrix()
        glTranslatef(100, -2, i)
        tree()
        glPopMatrix()


def wall():
    """Draw wall segment"""
    materialProperty()
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[31])
    glBegin(GL_QUADS)
    glTexCoord2f(1.0, 1.0)
    glVertex3f(10, 4, 3)
    glTexCoord2f(0.0, 1.0)
    glVertex3f(0, 4, 3)
    glTexCoord2f(0.0, 0.0)
    glVertex3f(0, 0, 3)
    glTexCoord2f(1.0, 0.0)
    glVertex3f(10, 0, 3)
    glEnd()
    glDisable(GL_TEXTURE_2D)


def walls():
    """Draw all walls"""
    for i in range(20, 101, 10):
        glPushMatrix()
        glTranslatef(i, -20, 60)
        wall()
        glPopMatrix()
    
    for i in range(-80, -9, 10):
        glPushMatrix()
        glTranslatef(i, -20, 60)
        wall()
        glPopMatrix()
    
    for i in range(-80, 101, 10):
        glPushMatrix()
        glTranslatef(i, -20, -70)
        wall()
        glPopMatrix()
    
    for i in range(-57, 64, 10):
        glPushMatrix()
        glTranslatef(-83, -20, i)
        glRotatef(90, 0, 1, 0)
        wall()
        glPopMatrix()
    
    for i in range(-57, 64, 10):
        glPushMatrix()
        glTranslatef(107, -20, i)
        glRotatef(90, 0, 1, 0)
        wall()
        glPopMatrix()


def streetLampbody():
    """Draw street lamp body"""
    glPushMatrix()
    glRotatef(90, 1, 0, 0)
    glScalef(0.5, 0.5, 1)
    drawCylinder(0.1, 0.1, 0.1, 0.05, 0.05, 0.05)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, -19, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 0.2)
    drawTorus(0.1, 0.1, 0.1, 0.05, 0.05, 0.05, 2, 5, 32, 64)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 0, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 0.2)
    drawTorus(0.1, 0.1, 0.1, 0.05, 0.05, 0.05, 2, 5, 32, 64)
    glPopMatrix()


def spotLight1():
    """Set up spot light 1"""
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


def streetLight1():
    """Draw street light 1"""
    global switchOne
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [0.7, 0.7, 0.7, 1.0]
    mat_ambient_color = [0.8, 0.8, 0.2, 1.0]
    mat_diffuse = [1.000, 0.843, 0.000, 1.0]
    high_shininess = [100.0]
    mat_emission = [1, 1, 1, 1.0]
    
    glPushMatrix()
    glTranslatef(0, 2, 0)
    glScalef(2, 2, 2)
    glMaterialfv(GL_FRONT, GL_AMBIENT, no_mat)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, no_mat)
    glMaterialfv(GL_FRONT, GL_SHININESS, high_shininess)
    if switchOne:
        glMaterialfv(GL_FRONT, GL_EMISSION, mat_emission)
    else:
        glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    glutSolidSphere(1.0, 16, 16)
    glPopMatrix()
    
    streetLampbody()


def spotLight2():
    """Set up spot light 2"""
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


def streetLight2():
    """Draw street light 2"""
    global switchTwo
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [0.7, 0.7, 0.7, 1.0]
    mat_ambient_color = [0.8, 0.8, 0.2, 1.0]
    mat_diffuse = [1.000, 0.843, 0.000, 1.0]
    high_shininess = [100.0]
    mat_emission = [1, 1, 1, 1.0]
    
    glPushMatrix()
    glTranslatef(0, 2, 0)
    glScalef(2, 2, 2)
    glMaterialfv(GL_FRONT, GL_AMBIENT, no_mat)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, no_mat)
    glMaterialfv(GL_FRONT, GL_SHININESS, high_shininess)
    if switchTwo:
        glMaterialfv(GL_FRONT, GL_EMISSION, mat_emission)
    else:
        glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    glutSolidSphere(1.0, 16, 16)
    glPopMatrix()
    
    streetLampbody()


def spotLight3():
    """Set up spot light 3"""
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


def streetLight3():
    """Draw street light 3"""
    global switchThree
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [0.7, 0.7, 0.7, 1.0]
    mat_ambient_color = [0.8, 0.8, 0.2, 1.0]
    mat_diffuse = [1.000, 0.843, 0.000, 1.0]
    high_shininess = [100.0]
    mat_emission = [1, 1, 1, 1.0]
    
    glPushMatrix()
    glTranslatef(0, 2, 0)
    glScalef(2, 2, 2)
    glMaterialfv(GL_FRONT, GL_AMBIENT, no_mat)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, no_mat)
    glMaterialfv(GL_FRONT, GL_SHININESS, high_shininess)
    if switchThree:
        glMaterialfv(GL_FRONT, GL_EMISSION, mat_emission)
    else:
        glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    glutSolidSphere(1.0, 16, 16)
    glPopMatrix()
    
    streetLampbody()


def spotLight4():
    """Set up spot light 4"""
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


def streetLight4():
    """Draw street light 4"""
    global switchFour
    no_mat = [0.0, 0.0, 0.0, 1.0]
    mat_ambient = [0.7, 0.7, 0.7, 1.0]
    mat_ambient_color = [0.8, 0.8, 0.2, 1.0]
    mat_diffuse = [1.000, 0.843, 0.000, 1.0]
    high_shininess = [100.0]
    mat_emission = [1, 1, 1, 1.0]
    
    glPushMatrix()
    glTranslatef(0, 2, 0)
    glScalef(2, 2, 2)
    glMaterialfv(GL_FRONT, GL_AMBIENT, no_mat)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, no_mat)
    glMaterialfv(GL_FRONT, GL_SHININESS, high_shininess)
    if switchFour:
        glMaterialfv(GL_FRONT, GL_EMISSION, mat_emission)
    else:
        glMaterialfv(GL_FRONT, GL_EMISSION, no_mat)
    glutSolidSphere(1.0, 16, 16)
    glPopMatrix()
    
    streetLampbody()


def bench1():
    """Draw bench type 1"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[16])
    glScalef(2, 0.5, 0.5)
    drawBox()
    glDisable(GL_TEXTURE_2D)


def bench2():
    """Draw bench type 2"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, ID2[19])
    glScalef(2, 0.5, 0.5)
    drawBox()
    glDisable(GL_TEXTURE_2D)