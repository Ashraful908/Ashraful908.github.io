from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
from amusement_park import *


def nCr(n, r):
    """Calculate binomial coefficient"""
    if r > n // 2:
        r = n - r  # because C(n, r) == C(n, n - r)
    ans = 1
    
    for i in range(1, r + 1):
        ans *= n - r + i
        ans //= i
    
    return ans


def BezierCurve(t, xy, L, ctrlpoints):
    """Calculate bezier curve point at parameter t"""
    y = 0
    x = 0
    t = min(t, 1.0)
    
    for i in range(L + 1):
        ncr = nCr(L, i)
        oneMinusTpow = pow(1 - t, L - i)
        tPow = pow(t, i)
        coef = oneMinusTpow * tPow * ncr
        x += coef * ctrlpoints[i][0]
        y += coef * ctrlpoints[i][1]
    
    xy[0] = float(x)
    xy[1] = float(y)


def showControlPoints(L, ctrlpoints):
    """Show control points for debugging"""
    glPointSize(5.0)
    glColor3f(1.0, 0.0, 1.0)
    glBegin(GL_POINTS)
    for i in range(L + 1):
        glVertex3fv(ctrlpoints[i])
    glEnd()


def setNormal(x1, y1, z1, x2, y2, z2, x3, y3, z3):
    """Set normal for surface"""
    Ux = x2 - x1
    Uy = y2 - y1
    Uz = z2 - z1
    
    Vx = x3 - x1
    Vy = y3 - y1
    Vz = z3 - z1
    
    Nx = Uy * Vz - Uz * Vy
    Ny = Uz * Vx - Ux * Vz
    Nz = Ux * Vy - Uy * Vx
    
    glNormal3f(-Nx, -Ny, -Nz)


def balloonBezier():
    """Draw balloon using bezier curve"""
    global show
    L = 5
    balloonctrlpoints = [
        [0.0, 0.0, 0.0], [0.7, 0.8, 0],
        [2, 0.9, 0], [2.3, 0.5, 0],
        [2.5, 0.1, 0], [2.4, 0, 0]
    ]
    
    startx = 0
    endx = balloonctrlpoints[L][0]
    dx = (endx - startx) / nt
    dtheta = 2 * PI / ntheta
    
    t = 0
    dt = 1.0 / nt
    xy = [0, 0]
    BezierCurve(t, xy, 5, balloonctrlpoints)
    x = xy[0]
    r = xy[1]
    
    for i in range(nt):
        theta = 0
        t += dt
        BezierCurve(t, xy, 5, balloonctrlpoints)
        x1 = xy[0]
        r1 = xy[1]
        
        glBegin(GL_QUAD_STRIP)
        for j in range(ntheta + 1):
            theta += dtheta
            cosa = math.cos(theta)
            sina = math.sin(theta)
            y = r * cosa
            y1 = r1 * cosa
            z = r * sina
            z1 = r1 * sina
            
            glVertex3f(x, y, z)
            
            if j > 0:
                setNormal(p1x, p1y, p1z, p2x, p2y, p2z, x, y, z)
            else:
                p1x = x
                p1y = y
                p1z = z
                p2x = x1
                p2y = y1
                p2z = z1
            
            glVertex3f(x1, y1, z1)
        glEnd()
        x = x1
        r = r1
    
    if show:
        showControlPoints(L, balloonctrlpoints)


def drawFlag():
    """Draw flag using bezier curves"""
    global xf, yf, show
    L = 3
    ctrlpoints1 = [
        [0, 0, 0], [3.5, 0 + yf, 0], [3.5, 0 - yf, 0], [7 + xf, 0, 0]
    ]
    
    ctrlpoints2 = [
        [0, 5, 0], [3.5, 5 + yf, 0], [3.5, 5 - yf, 0], [7 + xf, 5, 0]
    ]
    
    startx = 0
    endx = ctrlpoints1[L][0]
    t = 0
    xy1 = [0, 0]
    xy2 = [0, 0]
    dt = 1.0 / nt
    
    glBegin(GL_QUAD_STRIP)
    for i in range(nt):
        BezierCurve(t, xy1, L, ctrlpoints1)
        x1 = xy1[0]
        y1 = xy1[1]
        glVertex3f(x1, y1, 0)
        BezierCurve(t, xy2, L, ctrlpoints2)
        x2 = xy2[0]
        y2 = xy2[1]
        glVertex3f(x2, y2, 0)
        t += dt
    
    glEnd()
    
    if show:
        showControlPoints(L, ctrlpoints1)
        showControlPoints(L, ctrlpoints2)


def balloon():
    """Draw complete balloon"""
    glPushMatrix()
    glRotatef(90, 0, 0, 1)
    glScalef(2, 2.5, 2)
    balloonBezier()
    glPopMatrix()


def balloonLine():
    """Draw balloon string"""
    matCurve(0, 0, 0)
    glBegin(GL_LINES)
    glVertex2f(1, 10)
    glVertex2f(1, 1)
    glEnd()


def balloons():
    """Draw multiple balloons"""
    matCurve(1, 0, 0)
    glPushMatrix()
    glTranslatef(3, -10, 0.6)
    balloon()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.8, -19, 0.6)
    balloonLine()
    glPopMatrix()
    
    matCurve(0, 0, 1)
    glPushMatrix()
    glTranslatef(6.2, -11, 0.6)
    balloon()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.8, -18, 0.6)
    glRotatef(-22, 0, 0, 1)
    balloonLine()
    glPopMatrix()
    
    matCurve(1, 1, 0)
    glPushMatrix()
    glTranslatef(0, -11, 0.6)
    balloon()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.8, -18, 0.6)
    glRotatef(22, 0, 0, 1)
    balloonLine()
    glPopMatrix()
    
    matCurve(1, 0.5, 0)
    glPushMatrix()
    glTranslatef(3, -13, 2.6)
    balloon()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.8, -20, 0.6)
    glRotatef(16, 1, 0, 0)
    balloonLine()
    glPopMatrix()
    
    matCurve(1, 0, 1)
    glPushMatrix()
    glTranslatef(3, -13, -1.8)
    balloon()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(1.8, -20, 0.6)
    glRotatef(-14, 1, 0, 0)
    balloonLine()
    glPopMatrix()


def cart():
    """Draw balloon cart"""
    materialProperty()
    glEnable(GL_TEXTURE_2D)
    
    glBindTexture(GL_TEXTURE_2D, ID2[26])
    glPushMatrix()
    glScalef(1, 2, 1)
    quad1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 0, -5)
    glScalef(1, 2, 1)
    quad1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 0, -2)
    quad2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(10, 0, -2)
    quad2()
    glPopMatrix()
    
    glBindTexture(GL_TEXTURE_2D, ID2[4])
    glPushMatrix()
    glTranslatef(0, 11, -2)
    glRotatef(90, 1, 0, 0)
    glScalef(1, 1.25, 1)
    quad1()
    glPopMatrix()
    
    glDisable(GL_TEXTURE_2D)


def balloonCart():
    """Draw complete balloon cart"""
    balloons()
    
    glPushMatrix()
    glTranslatef(0, -20, 0)
    glScalef(0.5, 0.5, 1)
    cart()
    glPopMatrix()


def flagpole():
    """Draw flagpole"""
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 1.5)
    drawCylinder(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glScalef(0.5, 0.5, 0.5)
    drawSphere(0.502, 0, 0, 0.26, 0, 0)
    glPopMatrix()
    
    matCurve(0, 0, 1)
    drawFlag()


def flagpole1():
    """Draw flagpole variant 1"""
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 1.5)
    drawCylinder(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glScalef(0.5, 0.5, 0.5)
    drawSphere(0.502, 0, 0, 0.26, 0, 0)
    glPopMatrix()
    
    matCurve(1, 1, 0)
    drawFlag()


def flagpole2():
    """Draw flagpole variant 2"""
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 1.5)
    drawCylinder(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glScalef(0.5, 0.5, 0.5)
    drawSphere(0.502, 0, 0, 0.26, 0, 0)
    glPopMatrix()
    
    matCurve(1, 0.5, 0)
    drawFlag()


def flagpole3():
    """Draw flagpole variant 3"""
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glRotatef(90, 1, 0, 0)
    glScalef(0.2, 0.2, 1.5)
    drawCylinder(1, 0, 0, 0.5, 0, 0)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 5.5, 0)
    glScalef(0.5, 0.5, 0.5)
    drawSphere(0.502, 0, 0, 0.26, 0, 0)
    glPopMatrix()
    
    matCurve(1, 0, 1)
    drawFlag()


# Import quad1 and quad2 from decorations
from decorations import quad1, quad2