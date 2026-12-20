import tkinter as tk
import random
import math

# ---------- Settings ----------
WIDTH, HEIGHT = 600, 400
IDLE_SPEED = 1        # speed in the idle state
FEED_SPEED = 3        # speed in the feeding state
EAT_DIST = 6          # how close the mouth must be to the food
TICK_MS = 30          # frame interval

FISH_RIGHT = "><(((O>"
FISH_LEFT = "<O)))><"
FONT = ("Courier", 14, "bold")
COLOR = "#FFFFFF"

# ---------- Window ----------
root = tk.Tk()
root.title(" ")
root.overrideredirect(False)
root.resizable(False, False)
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#000000")
canvas.pack()
 
# ---------- Fish ----------
fish = canvas.create_text(300, 100, text=FISH_RIGHT, font=FONT, fill=COLOR)
x1, _, x2, _ = canvas.bbox(fish)
HALF_W = (x2 - x1) / 2            # half the fish's width (for mouth positioning)

state = "idle"                    # "idle" or "feeding"
destination = None                # idle target: (x, y) or None

# ---------- Food ----------
foods = {}                        # {canvas food ID: (x, y)}
bubbles = set()


def spawn_bubble(x, y):
    bubble_id = canvas.create_oval(x - 4, y - 4, x + 4, y + 4, outline=COLOR)
    bubbles.add(bubble_id)


def update_bubbles():
    for bubble_id in list(bubbles):
        canvas.move(bubble_id, random.choice((-1, 1)), -2)
        if canvas.coords(bubble_id)[1] <= 0:
            canvas.delete(bubble_id)
            bubbles.remove(bubble_id)


def spawn_idle_bubble():
    if state == "idle":
        spawn_bubble(*mouth_pos(*canvas.coords(fish)))
    root.after(random.randint(5000, 20000), spawn_idle_bubble)


def spawn_food(event):
    food_id = canvas.create_text(event.x, event.y, text="*", font=FONT, fill=COLOR)
    foods[food_id] = (event.x, event.y)


def eat(food_id):
    spawn_bubble(*foods[food_id])
    canvas.delete(food_id)
    del foods[food_id]


def nearest_food(x, y):
    """Return the ID of the nearest food item (using the hypotenuse)."""
    best_id, best_dist = None, math.inf
    for food_id, (fx, fy) in foods.items():
        d = math.hypot(fx - x, fy - y)
        if d < best_dist:
            best_id, best_dist = food_id, d
    return best_id


# ---------- Movement ----------
def face(step_x):
    """Turn the fish to face its direction of movement along the x-axis."""
    if step_x > 0:
        canvas.itemconfig(fish, text=FISH_RIGHT)
    elif step_x < 0:
        canvas.itemconfig(fish, text=FISH_LEFT)


def move_towards(x, y, tx, ty, speed):
    """Take a step toward the target (tx, ty). Return True if the target is reached."""
    ddx, ddy = tx - x, ty - y
    dist = math.hypot(ddx, ddy)

    if dist <= speed:                     # final step lands exactly on the target
        canvas.move(fish, ddx, ddy)
        face(ddx)
        return True

    step_x = ddx / dist * speed           # unit direction vector × speed
    step_y = ddy / dist * speed
    canvas.move(fish, step_x, step_y)
    face(step_x)
    return False


def mouth_pos(x, y):
    """Get the mouth coordinates based on which way the fish is facing."""
    if canvas.itemcget(fish, "text") == FISH_RIGHT:
        return x + HALF_W, y
    return x - HALF_W, y


def choose_destination(x, y):
    """Choose a random nearby point inside the aquarium."""
    x, y = int(x), int(y)
    tx = random.randint(max(50, x - 100), min(WIDTH - 50, x + 100))
    ty = random.randint(max(30, y - 30), min(HEIGHT - 20, y + 30))
    return tx, ty


# ---------- States ----------
def idle_step(x, y):
    global destination
    if destination is None:
        destination = choose_destination(x, y)
    tx, ty = destination
    if move_towards(x, y, tx, ty, IDLE_SPEED):
        destination = None                # reached; choose a new point next frame


def feeding_step(x, y):
    food_id = nearest_food(x, y)
    fx, fy = foods[food_id]
    arrived = move_towards(x, y, fx, fy, FEED_SPEED)

    mx, my = mouth_pos(*canvas.coords(fish))
    # Eat when the mouth is near the food; arrived is a fallback
    # in case the fish approaches vertically and its mouth is beside the food.
    if arrived or math.hypot(fx - mx, fy - my) < EAT_DIST:
        eat(food_id)


def update():
    global state, destination
    x, y = canvas.coords(fish)

    new_state = "feeding" if foods else "idle"
    if new_state != state:
        state = new_state
        destination = None                # don't swim toward the old idle target

    if state == "feeding":
        feeding_step(x, y)
    else:
        idle_step(x, y)

    update_bubbles()
    root.after(TICK_MS, update)


canvas.bind("<ButtonPress-1>", spawn_food)
update()
root.after(random.randint(5000, 20000), spawn_idle_bubble)
root.mainloop()