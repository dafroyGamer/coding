
# ==========================================
# 1. Function and Interfaces
# ==========================================
This chapter introduces a module called jupyturtle, which allows you to create sim‐
ple drawings by giving instructions to an imaginary turtle. We will use this module to
write functions that draw squares, polygons, and circles—and to demonstrate inter‐
face design, which is a way of designing functions that work together

# ==========================================
# 2. The jupyturtle Module (p.1)
# ==========================================
To use the jupyturtle module, we can import it like this:
import jupyturtle
(Also download the jupy if you use vsc and Create: New Jupyter Notebook click enter then %pip install jupyturtle, after that you can use the import)

Now we can use the functions defined in the module, like make_turtle and forward:
jupyturtle.make_turtle()
jupyturtle.forward(100)
# pretend theres photos down here

make_turtle creates a canvas, which is a space on the screen where we can draw, and
a turtle, which is represented by a circular shell and a triangular head. The circle
shows the location of the turtle and the triangle indicates the direction it is facing.

forward moves the turtle a given distance in the direction it’s facing, drawing a line
segment along the way. The distance is in arbitrary units—the actual size depends on
your computer’s screen.

We will use functions defined in the jupyturtle module many times, so it would be
nice if we did not have to write the name of the module every time. That’s possible if
we import the module like this:
from jupyturtle import make_turtle, forward

This version of the import statement imports make_turtle and forward from the
jupyturtle module so we can call them like this:
make_turtle()
forward(100)

jupyturtle provides two other functions we’ll use, called left and right. We’ll
import them like this:
from jupyturtle import left, right

left causes the turtle to turn left. It takes one argument, which is the angle of the
turn in degrees. For example, we can make a 90 degree left turn like this:
make_turtle()
forward(50)
left(90)
forward(50)
This program moves the turtle east and then north, leaving two line segments behind.
Before you go on, see if you can modify the program to make a square.

# ==========================================
# 3. Making square (p.2)
# ==========================================
