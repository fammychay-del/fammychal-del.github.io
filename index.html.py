import turtle
import random

# ---------- Screen ----------
screen = turtle.Screen()
screen.bgcolor("#10131f")  # dark background for contrast

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# ---------- Petal ----------
def draw_petal(size):
    """Draw a single irregular petal"""
    curve = random.randint(40, 70)
    t.circle(size, curve)
    t.left(180 - curve)
    t.circle(size, curve)
    t.left(180 - curve)

# ---------- Single Flower ----------
def draw_flower(x, y, size):
    """Draw one realistic purple flower at (x, y)"""
    t.penup()
    t.goto(x, y)
    t.setheading(random.randint(0, 360))
    t.pendown()

    # Outer petals (dark purple)
    t.color(random.choice(["#5e3c88", "#6a4c93", "#4b3073"]))
    t.begin_fill()
    for _ in range(random.randint(7, 9)):
        draw_petal(size)
        t.left(360 / random.randint(7, 9))
    t.end_fill()

    # Inner petals (lighter purple)
    t.color(random.choice(["#9b7bd3", "#ab85e0", "#a27ed6"]))
    t.begin_fill()
    for _ in range(random.randint(5, 7)):
        draw_petal(size * 0.6)
        t.left(360 / random.randint(5, 7))
    t.end_fill()

    # Flower center (soft yellow)
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("#f1e6b2")
    t.dot(size * 0.5)

# ---------- Stem ----------
def draw_stem(x, y, angle, length):
    """Draw a slightly curved green stem"""
    t.penup()
    t.goto(x, y)
    t.setheading(angle)
    t.pendown()
    t.color("#4f7f55")
    t.width(1.5)
    for _ in range(length):
        t.forward(1)
        t.left(random.uniform(-1.5, 1.5))
    return t.xcor(), t.ycor()

# ---------- Bouquet ----------
def draw_bouquet(num_flowers=20):
    base_x, base_y = 0, -250

    # Draw back flowers first (smaller, darker)
    for _ in range(num_flowers // 2):
        angle = random.randint(75, 105)
        stem_length = random.randint(150, 220)
        stem_x, stem_y = draw_stem(
            base_x + random.randint(-30, 30),
            base_y,
            angle,
            stem_length
        )
        draw_flower(
            stem_x + random.randint(-5, 5),
            stem_y + random.randint(-5, 5),
            random.randint(15, 20)
        )

    # Draw front flowers (larger, brighter)
    for _ in range(num_flowers // 2, num_flowers):
        angle = random.randint(70, 110)
        stem_length = random.randint(180, 260)
        stem_x, stem_y = draw_stem(
            base_x + random.randint(-20, 20),
            base_y,
            angle,
            stem_length
        )
        draw_flower(
            stem_x + random.randint(-5, 5),
            stem_y + random.randint(-5, 5),
            random.randint(20, 30)
        )

# ---------- Draw the bouquet ----------
draw_bouquet(num_flowers=25)  # Adjust number for more flowers

screen.mainloop()
