import turtle
import math
import time

# --- Helper Functions ---

def draw_state_box(t, x, y, width, height, label, color):
    t.penup()
    t.goto(x - width/2, y - height/2)
    t.pendown()
    t.color("black", color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()
    
    t.penup()
    t.goto(x, y - 10)
    t.color("black")
    t.write(label, align="center", font=("Arial", 10, "bold"))

def draw_transition(t, start_x, start_y, end_x, end_y, label, offset_y=10):
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()
    t.pensize(2)
    t.goto(end_x, end_y)
    
    angle = math.degrees(math.atan2(end_y - start_y, end_x - start_x))
    t.setheading(angle)
    t.shape("classic")
    t.shapesize(stretch_wid=0.5, stretch_len=0.5)
    t.stamp()
    
    mid_x, mid_y = (start_x + end_x) / 2, (start_y + end_y) / 2
    t.penup()
    t.goto(mid_x, mid_y + offset_y)
    t.setheading(0)
    t.color("darkred")
    t.write(label, align="center", font=("Arial", 9, "italic"))
    t.color("black")

# --- Presentation Logic ---

# Global flag to prevent double-drawing if spacebar is mashed
has_transitioned = False 
text_turtle = turtle.Turtle()
text_turtle.hideturtle()
text_turtle.penup()

def draw_5_state_base(pen, bw, bh):
    """Draws the standard 5 states and their transitions."""
    pen.penup()
    pen.goto(0, 270)
    pen.write("Operating System Process States", align="center", font=("Arial", 18, "bold", "underline"))

    # Draw the 5 Core States (RAM)
    draw_state_box(pen, -320, 120, bw, bh, "New", "lightblue")
    draw_state_box(pen, -120, 120, bw, bh, "Ready", "lightgreen")
    draw_state_box(pen, 120, 120, bw, bh, "Running", "lightpink")
    draw_state_box(pen, 320, 120, bw, bh, "Terminated", "lightgrey")
    draw_state_box(pen, 0, 0, bw, bh, "Blocked\n(Waiting)", "khaki")

    # Draw Core Transitions
    draw_transition(pen, -265, 120, -175, 120, "Admitted", 5)
    draw_transition(pen, -65, 130, 65, 130, "Dispatch", 5)
    draw_transition(pen, 65, 110, -65, 110, "Interrupt", -15)
    draw_transition(pen, 175, 120, 265, 120, "Exit", 5)
    draw_transition(pen, 120, 95, 20, 25, "I/O Wait", 5)
    draw_transition(pen, -20, 25, -120, 95, "I/O Complete", 5)

    # Prompt user to continue
    text_turtle.goto(0, -200)
    text_turtle.color("blue")
    text_turtle.write("5-State Model Complete.\nPress the SPACEBAR to simulate full RAM and transition to the 7-State Model.", align="center", font=("Arial", 12, "bold"))

def transition_to_7_state():
    """Triggered by the spacebar to add the 7-state elements."""
    global has_transitioned
    if has_transitioned: return # Prevent running twice
    has_transitioned = True

    # Clear the "Press Spacebar" text
    text_turtle.clear()
    
    pen = turtle.Turtle()
    pen.speed(3)
    pen.hideturtle()
    bw, bh = 110, 50

    # Draw a boundary line to separate RAM from the Hard Disk
    pen.penup()
    pen.goto(-400, -50)
    pen.pendown()
    pen.color("gray")
    pen.pensize(2)
    for _ in range(40):
        pen.forward(10)
        pen.penup()
        pen.forward(10)
        pen.pendown()
    pen.penup()
    pen.goto(-320, -40)
    pen.write("Main Memory (RAM) ⬆", font=("Arial", 10, "bold"))
    pen.goto(-320, -70)
    pen.write("Hard Disk (Swap Space) ⬇", font=("Arial", 10, "bold"))

    # Add the Suspended States
    draw_state_box(pen, -120, -160, bw, bh, "Suspend\nReady", "plum")
    draw_state_box(pen, 0, -160, bw, bh, "Suspend\nBlocked", "plum")

    # Draw the Swapping Transitions
    draw_transition(pen, 0, -25, 0, -135, "Swap Out", 5) 
    draw_transition(pen, -55, -160, -65, -160, "I/O Complete", 10) 
    draw_transition(pen, -135, -135, -135, 95, "Swap In", -45) 
    draw_transition(pen, -105, 95, -105, -135, "Swap Out", 5) 

    text_turtle.goto(0, -250)
    text_turtle.color("black")
    text_turtle.write("7-State Model Complete. Click anywhere to exit.", align="center", font=("Arial", 12, "bold"))

def main():
    screen = turtle.Screen()
    screen.title("OS Process State Master Presentation")
    screen.setup(width=900, height=650)
    screen.bgcolor("#f0f4f8")

    pen = turtle.Turtle()
    pen.speed(3)
    pen.hideturtle()

    bw, bh = 110, 50 

    # Step 1: Draw the 5-state model
    draw_5_state_base(pen, bw, bh)

    # Step 2: Listen for the spacebar to trigger the 7-state expansion
    screen.listen()
    screen.onkey(transition_to_7_state, "space")

    # Keep window open
    screen.exitonclick()

if __name__ == "__main__":
    main()
