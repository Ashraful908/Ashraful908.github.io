from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys
from amusement_park import *
from rides import *
from decorations import *
from bezier_objects import *

# Import global variables
import amusement_park as ap
import rides as r
import decorations as d
import bezier_objects as b


def display():
    """Main display function"""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, 1, 1, 300)
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(ap.eyeX, ap.eyeY, ap.eyeZ, ap.refX, ap.refY, ap.refZ, 0, 1, 0)
    
    glEnable(GL_LIGHTING)
    
    # Sky
    glPushMatrix()
    sky(ap.eyeX + (0.05 * ap.refX), ap.eyeY + (0.05 * ap.refY), 
        ap.eyeZ + (0.05 * ap.refZ), 250, 250, 250)
    glPopMatrix()
    
    glEnable(GL_DEPTH_TEST)
    
    # Lights
    spotLight1()
    spotLight2()
    spotLight3()
    spotLight4()
    
    # Environment
    ground()
    walls()
    trees()
    
    # Benches
    for i in range(-70, -9, 20):
        glPushMatrix()
        glTranslatef(i, -20, 55)
        bench1()
        glPopMatrix()
    
    for i in range(-60, -19, 20):
        glPushMatrix()
        glTranslatef(i, -20, 55)
        bench2()
        glPopMatrix()
    
    for i in range(30, 101, 20):
        glPushMatrix()
        glTranslatef(i, -20, 55)
        bench1()
        glPopMatrix()
    
    for i in range(40, 91, 20):
        glPushMatrix()
        glTranslatef(i, -20, 55)
        bench2()
        glPopMatrix()
    
    # Street lights
    glPushMatrix()
    glTranslatef(-25, 0, 0)
    streetLight1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(50, 0, 0)
    streetLight2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(50, 0, 30)
    streetLight3()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-25, 0, 30)
    streetLight4()
    glPopMatrix()
    
    # Buildings and rides
    glPushMatrix()
    glTranslatef(0, 0, 10)
    cafeteria()
    glPopMatrix()
    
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
    
    # Balloon carts
    glPushMatrix()
    glTranslatef(-30, 0, 40)
    balloonCart()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-60, 0, 40)
    balloonCart()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(45, 0, 48)
    balloonCart()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(80, 0, 48)
    balloonCart()
    glPopMatrix()
    
    # Flagpoles
    glPushMatrix()
    glTranslatef(15, 0, -3)
    flagpole()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5, 0, -3)
    flagpole1()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(25, 0, -3)
    flagpole2()
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-5, 0, -3)
    flagpole3()
    glPopMatrix()
    
    glDisable(GL_LIGHTING)
    
    glFlush()
    glutSwapBuffers()


def keyboardListener(key, x, y):
    """Handle keyboard input"""
    global eyeX, eyeY, eyeZ, refX, refY, refZ
    
    if key == b'w':  # Move eye point upwards along Y axis
        ap.eyeY += 1.0
    elif key == b's':  # Move eye point downwards along Y axis
        ap.eyeY -= 1.0
    elif key == b'a':  # Move eye point left along X axis
        ap.eyeX -= 1.0
    elif key == b'd':  # Move eye point right along X axis
        ap.eyeX += 1.0
    elif key == b'o':  # Zoom out
        ap.eyeZ += 1
    elif key == b'i':  # Zoom in
        ap.eyeZ -= 1
    elif key == b'q':  # Back to default eye point and ref point
        ap.eyeX = 0.0
        ap.eyeY = 2.0
        ap.eyeZ = 30.0
        ap.refX = 0.0
        ap.refY = 0.0
        ap.refZ = 0.0
    elif key == b'j':  # Move ref point upwards along Y axis
        ap.refY += 1.0
    elif key == b'n':  # Move ref point downwards along Y axis
        ap.refY -= 1.0
    elif key == b'b':  # Move ref point left along X axis
        ap.refX -= 1.0
    elif key == b'm':  # Move eye point right along X axis
        ap.refX += 1.0
    elif key == b'k':  # Move ref point away from screen/ along z axis
        ap.refZ += 1
    elif key == b'l':  # Move ref point towards screen/ along z axis
        ap.refZ -= 1
    elif key == b'1':  # Orbiter
        ap.orbiterFlag = not ap.orbiterFlag
    elif key == b'2':  # Ferriswheel
        ap.fanSwitch = not ap.fanSwitch
    elif key == b'3':  # Skydrop
        ap.skyDropFlag = not ap.skyDropFlag
    elif key == b'4':  # Complex orbiter
        ap.cmOrbiterFlag = not ap.cmOrbiterFlag
    elif key == b'5':  # Pirate boat
        ap.pirateBoatFlag = not ap.pirateBoatFlag
    elif key == b'6':  # Spot light 1
        ap.switchOne = not ap.switchOne
        if ap.switchOne:
            glEnable(GL_LIGHT1)
        else:
            glDisable(GL_LIGHT1)
    elif key == b'7':  # Spot light 2
        ap.switchTwo = not ap.switchTwo
        if ap.switchTwo:
            glEnable(GL_LIGHT2)
        else:
            glDisable(GL_LIGHT2)
    elif key == b'8':  # Spot light 3
        ap.switchThree = not ap.switchThree
        if ap.switchThree:
            glEnable(GL_LIGHT3)
        else:
            glDisable(GL_LIGHT3)
    elif key == b'9':  # Spot light 4
        ap.switchFour = not ap.switchFour
        if ap.switchFour:
            glEnable(GL_LIGHT4)
        else:
            glDisable(GL_LIGHT4)
    elif key == b'z':  # Show control points
        ap.show = not ap.show
    elif key == b'g':  # Gate open/close
        ap.door1 = not ap.door1
    elif key == b'0':  # Day/night
        ap.day = not ap.day
        if ap.day:
            glEnable(GL_LIGHT0)
        else:
            glDisable(GL_LIGHT0)
    elif key == b'\x1b':  # Escape key
        sys.exit(1)
    
    glutPostRedisplay()


def animate():
    """Animation function"""
    # Sky drop animation
    if ap.skyDropFlag:
        if ap.upFlag:
            ap.skyDropPos += 0.5
            if ap.skyDropPos >= 80:
                ap.upFlag = False
        else:
            if ap.downFlag1 and not ap.downFlag2 and not ap.downFlag3:
                ap.skyDropPos -= 2
                if ap.skyDropPos <= 5:
                    ap.upFlag = True
                    ap.downFlag1 = False
                    ap.downFlag2 = True
                    ap.downFlag3 = False
            elif not ap.downFlag1 and ap.downFlag2 and not ap.downFlag3:
                ap.skyDropPos -= 3
                if ap.skyDropPos <= 45:
                    ap.upFlag = True
                    ap.downFlag1 = False
                    ap.downFlag2 = False
                    ap.downFlag3 = True
            elif not ap.downFlag1 and not ap.downFlag2 and ap.downFlag3:
                ap.skyDropPos -= 4
                if ap.skyDropPos <= 15:
                    ap.upFlag = True
                    ap.downFlag1 = True
                    ap.downFlag2 = False
                    ap.downFlag3 = False
    else:
        ap.skyDropPos -= 2
        if ap.skyDropPos <= 2:
            ap.skyDropPos = 2
    
    # Complex orbiter animation
    if ap.cmOrbiterFlag:
        ap.cmOrbiterTheta += 10
        ap.cmOrbiterAlpha += 1
    
    # Pirate boat animation
    if ap.pirateBoatFlag:
        if ap.pirateBoatCheck:
            ap.pirateBoatTheta += 2
            if ap.pirateBoatTheta == 60:
                ap.pirateBoatCheck = False
        else:
            ap.pirateBoatTheta -= 2
            if ap.pirateBoatTheta == -70:
                ap.pirateBoatCheck = True
    else:
        if ap.pirateBoatTheta < 0:
            ap.pirateBoatTheta += 1
            if ap.pirateBoatTheta == 0:
                ap.pirateBoatTheta = 0
        elif ap.pirateBoatTheta > 0:
            ap.pirateBoatTheta -= 1
            if ap.pirateBoatTheta == 0:
                ap.pirateBoatTheta = 0
    
    # Ferris wheel animation
    if ap.fanSwitch:
        ap.theta += 2
        if ap.theta > 360.0:
            ap.theta -= 360.0 * (ap.theta // 360.0)
    
    # Orbiter animation
    if ap.orbiterFlag:
        ap.orbiterTheta += 3
        if ap.orbiterTheta > 360.0:
            ap.orbiterTheta -= 360.0 * (ap.theta // 360.0)
        
        ap.orbiterAlpha += 2
        if ap.orbiterAlpha >= 45:
            ap.orbiterAlpha = 45
    else:
        ap.orbiterAlpha -= 1
        if ap.orbiterAlpha <= -45:
            ap.orbiterAlpha = -45
        
        ap.orbiterTheta += 3
        if ap.orbiterAlpha == -45:
            ap.orbiterTheta = 0
    
    # Gate animation
    if ap.door1:
        ap.alpha += 10
        if ap.alpha > 90:
            ap.alpha = 90
    else:
        ap.alpha -= 10
        if ap.alpha < 0:
            ap.alpha = 0
    
    # Flag animation
    if ap.yflag:
        ap.yf += 0.1
        if ap.yf >= 2:
            ap.yflag = False
    else:
        ap.yf -= 0.1
        if ap.yf <= -2:
            ap.yflag = True
    
    if ap.xflag:
        ap.xf += 0.1
        if ap.xf >= 0.6:
            ap.xflag = False
    else:
        ap.xf -= 0.1
        if ap.xf <= -0.6:
            ap.xflag = True
    
    glutPostRedisplay()


def fullScreen(w, h):
    """Handle window resizing"""
    if h == 0:
        h = 1
    ratio = w / h
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    
    glViewport(0, 0, w, h)
    gluPerspective(60, ratio, 1, 500)
    glMatrixMode(GL_MODELVIEW)


def printInstructions():
    """Print control instructions"""
    print("To move Eye point:")
    print("w: up")
    print("s: down")
    print("a: left")
    print("d: right")
    print("i: zoom in")
    print("o: zoom out")
    print("      ")
    print("To move Camera point:")
    print("j: up")
    print("n: down")
    print("b: left")
    print("m: right")
    print("l: move nearer")
    print("k: move far")
    print("      ")
    print("Press q to move to default position")
    print("      ")
    print("To control Rides: ")
    print("1: Orbiter")
    print("2: Ferris Wheel")
    print("3: Sky Drop")
    print("4: Complex Orbiter")
    print("5: Pirate Boat")
    print("      ")
    print("To control lights: ")
    print("6: Spotlight 1")
    print("7: Spotlight 2")
    print("8: Spotlight 3")
    print("9: Spotlight 4")
    print("      ")
    print("Other controls: ")
    print("0: Day/Night")
    print("z: To show control points")
    print("g: Open/Close gates")


def main():
    """Main function"""
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    
    glutInitWindowPosition(100, 100)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"3D Amusement Park")
    
    glShadeModel(GL_SMOOTH)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_NORMALIZE)
    light()
    
    printInstructions()
    
    # Load textures
    LoadTexture2("textures/whiteground.png", 2)
    LoadTexture2("textures/whiteground.png", 3)
    LoadTexture2("textures/pirate-copy.png", 4)
    LoadTexture2("textures/red-metal.png", 5)
    LoadTexture2("textures/baskinrobbinslogo.png", 6)
    LoadTexture2("textures/pizzahut.png", 7)
    LoadTexture2("textures/dunkindonuts.png", 8)
    LoadTexture2("textures/front.png", 9)
    LoadTexture2("textures/back.png", 10)
    LoadTexture2("textures/right.png", 11)
    LoadTexture2("textures/left.png", 12)
    LoadTexture2("textures/skydrop.png", 13)
    LoadTexture2("textures/skydroplogo.png", 14)
    LoadTexture2("textures/grass.png", 15)
    LoadTexture2("textures/blackred.png", 16)
    LoadTexture2("textures/pinkblue.png", 17)
    LoadTexture2("textures/baskin-robin-ad.png", 18)
    LoadTexture2("textures/de5b9e.png", 19)
    LoadTexture2("textures/pinkorange.png", 20)
    LoadTexture2("textures/ff6d0d.png", 21)
    LoadTexture2("textures/dd.png", 22)
    LoadTexture2("textures/pizzahutad.png", 23)
    LoadTexture2("textures/bush.png", 24)
    LoadTexture2("textures/bushflower.png", 25)
    LoadTexture2("textures/brickwall.png", 26)
    LoadTexture2("textures/redwhite.png", 27)
    LoadTexture2("textures/up.png", 28)
    LoadTexture2("textures/nightsky.png", 29)
    LoadTexture2("textures/treebark.png", 30)
    LoadTexture2("textures/bush.png", 31)
    LoadTexture2("textures/purplewall.png", 32)
    
    glutReshapeFunc(fullScreen)
    glutKeyboardFunc(keyboardListener)
    glutDisplayFunc(display)
    glutIdleFunc(animate)
    glutMainLoop()


if __name__ == "__main__":
    main()