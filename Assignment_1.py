import turtle
import colorsys
import math
import random

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700


def draw_spiral_flower(t, center_x=-250, center_y=0, scale=1.0, petals=36, loops=420):
    """
    Draws a colorful spiral / star-flower pattern (left side).
    - t: turtle instance
    - center_x, center_y: center location
    - scale: size multiplier
    - petals: how quickly hue changes
    - loops: number of iterations
    """
    t.penup()
    t.goto(center_x, center_y)
    t.pendown()
    t.pensize(2)
    t.speed(0)
    turtle.colormode(1.0)

    h = 0.0
    n = petals
    for i in range(loops):
        # smooth cycling colour from HSV
        r, g, b = colorsys.hsv_to_rgb(h % 1.0, 1.0, 0.95)
        t.pencolor(r, g, b)
        t.left(145 + (i % 5))  # a bit of variation for interesting shape
        # draw a star-like arm
        for j in range(5):
            t.forward(220 * scale * (0.8 + 0.002 * i))
            t.left(150)
        # incremental hue change
        h += 1.0 / n
        # rotate a little for spiral effect
        t.right(i * 0.001)


def draw_spider_web(t, center_x=200, center_y=-20, max_radius=230, rings=12, spokes=24):
    """
    Draws a spider-web-like pattern (right side).
    - t: turtle instance
    - center_x, center_y: center location
    - max_radius: outer radius of the web
    - rings: number of concentric rings
    - spokes: number of radial lines
    """
    t.penup()
    t.goto(center_x, center_y)
    t.pendown()
    t.speed(0)
    t.pensize(2)
    turtle.colormode(1.0)

    # Draw radial spokes
    for i in range(spokes):
        angle = 360.0 * i / spokes
        t.penup()
        t.goto(center_x, center_y)
        t.setheading(angle)
        t.pendown()
        # color the spokes with slight hue variation
        hue = (i / spokes) * 0.75 + 0.1
        r, g, b = colorsys.hsv_to_rgb(hue % 1.0, 0.9, 0.9)
        t.pencolor(r, g, b)
        t.forward(max_radius)

    # Draw concentric rings with a slight wavy offset to look organic
    for ring in range(1, rings + 1):
        radius = (max_radius * ring) / rings
        # choose color per ring
        hue = (ring / rings) * 0.6 + 0.2
        r, g, b = colorsys.hsv_to_rgb(hue % 1.0, 0.85, 0.9)
        t.pencolor(r, g, b)
        t.penup()
        # start position on circumference
        t.goto(center_x + radius, center_y)
        t.setheading(90)
        t.pendown()
        # draw ring as many small arcs (wavy)
        arc_steps = 180
        for k in range(arc_steps):
            # small forward steps with a tiny heading change to approximate a circle
            wobble = math.sin((k / arc_steps) * 2 * math.pi * (1 + ring * 0.1)) * (0.6 + ring * 0.02)
            t.left(360.0 / arc_steps + wobble * 0.02)
            t.forward(2 * math.pi * radius / arc_steps)
    # Add a central decorative element
    t.penup()
    t.goto(center_x, center_y - 6)
    t.pendown()
    for i in range(8):
        hue = random.random()
        r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 0.95)
        t.pencolor(r, g, b)
        t.fillcolor(r, g, b)
        t.begin_fill()
        t.circle(6 + i * 1.0)
        t.end_fill()


def main():
    screen = turtle.Screen()
    screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
    screen.title("Assignment 1 — Two Patterns (Spiral Flower & Spider Web)")
    # black background to make colors pop
    screen.bgcolor("black")

    # Create turtle for spiral flower (left)
    t1 = turtle.Turtle()
    t1.hideturtle()
    t1.speed(0)

    # Create turtle for spider web (right)
    t2 = turtle.Turtle()
    t2.hideturtle()
    t2.speed(0)

    # Draw patterns
    draw_spiral_flower(t1, center_x=-280, center_y=-10, scale=1.0, petals=48, loops=360)
    draw_spider_web(t2, center_x=220, center_y=-20, max_radius=240, rings=14, spokes=28)

    # A short signature text (top center)
    sig = turtle.Turtle()
    sig.hideturtle()
    sig.penup()
    sig.color("white")
    sig.goto(0, SCREEN_HEIGHT // 2 - 50)
    sig.write("Assignment 1 — Two Patterns (Hands-on 2.1)  —  Black-Jack-3844",
              align="center", font=("Arial", 14, "normal"))

    # Optionally: save an image as postscript (uncomment to enable)
    # Note: this produces a .ps file which can be converted to PDF externally.
    # canvas = screen.getcanvas()
    # canvas.postscript(file="patterns_output.ps", colormode='color')

    # Keep the window open until user clicks
    screen.exitonclick()


if __name__ == "__main__":
    main()