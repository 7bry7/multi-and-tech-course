import turtle

# 1. Setup the screen and turtle
ts = turtle.getscreen()
t = turtle.Turtle()
t.speed(4)
t.width(3)

# Colors
black = "#000000"
flesh = "#FCCB96"
white = "#FFFFFF"
red = "#CC0000"     # Added for the tongue

# --- HELPER FUNCTIONS ---
def move_to(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def draw_filled_circle(radius, color):
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# --- DRAWING STEPS ---

# 2. Draw the Ears (Black)
move_to(-70, 100)
draw_filled_circle(60, black)

move_to(70, 100)
draw_filled_circle(60, black)

# 3. Draw the Main Head (Black)
move_to(0, -50)
draw_filled_circle(100, black)

# 4. Draw the Face Mask (Flesh Color)
move_to(0, -50)
draw_filled_circle(85, flesh)

move_to(-35, 20)
draw_filled_circle(35, flesh)

move_to(35, 20)
draw_filled_circle(35, flesh)

# 5. Draw the Eyes (White)
move_to(-25, 40)
t.color("black", "white")
t.begin_fill()
t.circle(15, 360)
t.end_fill()

move_to(25, 40)
t.color("black", "white")
t.begin_fill()
t.circle(15, 360)
t.end_fill()

# 6. Draw Pupils (Black)
move_to(-25, 45)
draw_filled_circle(5, black)

move_to(25, 45)
draw_filled_circle(5, black)

# 7. Draw the Nose
move_to(0, 5)
t.color(black)
t.begin_fill()
t.setheading(45)
t.circle(15, 360)
t.setheading(0)
t.end_fill()

# --- NEW SECTION: DEFINED MOUTH ---

# 8a. Draw the Open Mouth (Black)
move_to(-45, -15) # Start at left corner of mouth
t.color(black)
t.begin_fill()
t.right(90)       # Face down
t.circle(45, 180) # Draw deep U shape
t.left(90)        # Turn to close the top
t.forward(90)     # Close the line
t.end_fill()

# 8b. Draw the Tongue (Red)
# We draw two overlapping circles to make the "m" shape of the tongue
move_to(-5, -50) # Bottom left of tongue area
t.color(red)
t.begin_fill()
t.circle(15)
t.end_fill()

move_to(5, -50) # Bottom right of tongue area
t.begin_fill()
t.circle(15)
t.end_fill()

# Hide cursor and finish
t.hideturtle()
turtle.done()
