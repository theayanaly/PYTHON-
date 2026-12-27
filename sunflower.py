
import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Sunflower with Bees")

t = turtle.Turtle()
t.speed(0)
t.pensize(2)

# SUNFLOWER PETALS
t.penup()
t.goto(0, 0)
t.setheading(0)
t.pendown()

t.color("orange", "yellow")

for i in range(18):
    t.begin_fill()
    t.circle(100, 60)
    t.left(120)
    t.circle(100, 60)
    t.left(120)
    t.end_fill()
    t.left(20)

# FLOWER CENTER
t.penup()
t.goto(0, -20)
t.pendown()
t.color("saddlebrown", "brown")
t.begin_fill()
t.circle(35)
t.end_fill()

# SEEDS
for i in range(30):
    t.penup()
    t.goto(0, 0)
    t.setheading(i * 137.5)
    t.forward(i * 1.1)
    t.dot(4, "gold")

# STEM
t.penup()
t.goto(0, -20)
t.setheading(270)
t.pendown()
t.color("green")
t.pensize(9)
t.forward(180)

# LEAVES
t.pensize(2)
t.penup()
t.goto(0, -110)
t.setheading(150)
t.pendown()
t.color("darkgreen", "limegreen")
t.begin_fill()
t.circle(50, 90)
t.left(90)
t.circle(50, 90)
t.end_fill()

t.penup()
t.goto(0, -150)
t.setheading(30)
t.pendown()
t.begin_fill()
t.circle(-50, 90)
t.right(90)
t.circle(-50, 90)
t.end_fill()

# BEE FUNCTION
def draw_bee(x, y):
    bee = turtle.Turtle()
    bee.speed(0)
    bee.hideturtle()

    # Wings
    bee.penup()
    bee.goto(x - 7, y + 10)
    bee.dot(17, "white")
    bee.goto(x + 7, y + 10)
    bee.dot(17, "white")

    # Body
    bee.goto(x, y)
    bee.dot(28, "gold")

    # Black stripes
    bee.goto(x - 5, y)
    bee.dot(5, "black")
    bee.goto(x + 5, y)
    bee.dot(5, "black")

    # Eyes
    bee.goto(x + 9, y + 4)
    bee.dot(4, "black")

# THREE BEES
draw_bee(120, 120)
draw_bee(-140, 70)
draw_bee(150, -40)

# MESSAGE
t.penup()
t.goto(-100, -250)
t.color("darkgreen")
t.write("My Beautiful Sunflower!",
        font=("Arial", 18, "bold"))

t.hideturtle()
turtle.done()
