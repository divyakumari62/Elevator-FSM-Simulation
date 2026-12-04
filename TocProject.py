
import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.title("Elevator Control System | TOC Working Model")
root.geometry("1280x900")
root.minsize(1100, 780)
root.configure(bg="#0b1220")

# ---------------- COLORS ----------------

BG = "#0b1220"
PANEL = "#17243a"
CARD = "#22334d"
WHITE = "#f1f5f9"
MUTED = "#94a3b8"
BLUE = "#38bdf8"
TEAL = "#5eead4"
GREEN = "#34d399"
YELLOW = "#fbbf24"
RED = "#fb7185"
LINE = "#64748b"

# ---------------- FSM STATES ----------------

IDLE = "IDLE"
UP = "MOVING UP"
DOWN = "MOVING DOWN"
DOOR = "DOOR OPEN"

# ---------------- ELEVATOR VARIABLES ----------------

current_floor = 1
target_floor = 1

state = IDLE
previous_state = IDLE

current_y = 320
door_fraction = 0

movement_start_y = 320
movement_end_y = 320

current_input = "None"
last_transition = "Initial state: IDLE"

movement_speed = 3
animation_delay = 20

# Floor center positions on the elevator canvas
floor_y = {
    1: 320,
    2: 215,
    3: 110
}

# ---------------- WINDOW STYLE ----------------

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Elevator.Horizontal.TProgressbar",
    troughcolor="#0b1220",
    background=BLUE,
    bordercolor="#17243a",
    lightcolor=BLUE,
    darkcolor=BLUE,
    thickness=16
)

# =========================================================
# HEADER
# =========================================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=24, pady=(16, 8))

tk.Label(
    header,
    text="ELEVATOR CONTROL SYSTEM",
    font=("Segoe UI", 23, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w")

tk.Label(
    header,
    text="THEORY OF COMPUTATION  •  FINITE STATE MACHINE",
    font=("Segoe UI", 10, "bold"),
    fg=TEAL,
    bg=BG
).pack(anchor="w", pady=(4, 0))

# =========================================================
# INPUT CONTROLS
# =========================================================

controls = tk.Frame(root, bg=PANEL)
controls.pack(fill="x", padx=24, pady=8)

tk.Label(
    controls,
    text="SELECT DESTINATION",
    font=("Segoe UI", 10, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(side="left", padx=(14, 10), pady=12)

def make_floor_button(floor):

    return tk.Button(
        controls,
        text=f"FLOOR {floor}",
        font=("Segoe UI", 10, "bold"),
        bg=CARD,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground=BG,
        relief="flat",
        cursor="hand2",
        padx=16,
        pady=8,
        command=lambda: request_floor(floor)
    )

for floor in [1, 2, 3]:
    make_floor_button(floor).pack(side="left", padx=4)

tk.Label(
    controls,
    text="  Manual input:",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=PANEL
).pack(side="left", padx=(12, 4))

floor_entry = tk.Entry(
    controls,
    width=6,
    font=("Segoe UI", 11),
    justify="center"
)
floor_entry.pack(side="left", padx=5)

# =========================================================
# STATUS PANEL
# =========================================================

status_frame = tk.Frame(root, bg=BG)
status_frame.pack(fill="x", padx=24, pady=6)

def make_status_card(title, initial, color):

    card = tk.Frame(status_frame, bg=CARD)

    card.pack(
        side="left",
        fill="x",
        expand=True,
        padx=4
    )

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 9, "bold"),
        fg=MUTED,
        bg=CARD
    ).pack(anchor="w", padx=12, pady=(9, 2))

    label = tk.Label(
        card,
        text=initial,
        font=("Segoe UI", 15, "bold"),
        fg=color,
        bg=CARD
    )

    label.pack(anchor="w", padx=12, pady=(0, 9))

    return label

floor_status = make_status_card(
    "CURRENT FLOOR",
    "FLOOR 1",
    BLUE
)

state_status = make_status_card(
    "CURRENT STATE",
    IDLE,
    GREEN
)

destination_status = make_status_card(
    "DESTINATION",
    "NONE",
    YELLOW
)

door_status = make_status_card(
    "DOOR STATUS",
    "CLOSED",
    WHITE
)

# =========================================================
# MOVEMENT PROGRESS
# =========================================================

progress_frame = tk.Frame(root, bg=BG)
progress_frame.pack(fill="x", padx=28, pady=(5, 10))

tk.Label(
    progress_frame,
    text="MOVEMENT PROGRESS",
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg=BG
).pack(anchor="w")

progress = ttk.Progressbar(
    progress_frame,
    maximum=100,
    mode="determinate",
    style="Elevator.Horizontal.TProgressbar"
)
progress.pack(fill="x", pady=5)

# =========================================================
# MAIN CONTENT
# =========================================================

content = tk.Frame(root, bg=BG)
content.pack(fill="both", expand=True, padx=24, pady=5)

# LEFT PANEL - ELEVATOR MODEL

model_panel = tk.Frame(
    content,
    bg=PANEL,
    highlightbackground="#334155",
    highlightthickness=1
)

model_panel.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8)
)

tk.Label(
    model_panel,
    text="1. ELEVATOR SIMULATOR",
    font=("Segoe UI", 12, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", padx=16, pady=(12, 2))

tk.Label(
    model_panel,
    text="Live cabin movement between three floors",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=PANEL
).pack(anchor="w", padx=16)

model_canvas = tk.Canvas(
    model_panel,
    width=420,
    height=430,
    bg=PANEL,
    highlightthickness=0
)
model_canvas.pack(fill="both", expand=True, padx=5, pady=5)

# RIGHT PANEL - STATE DIAGRAM

diagram_panel = tk.Frame(
    content,
    bg=PANEL,
    highlightbackground="#334155",
    highlightthickness=1
)

diagram_panel.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(8, 0)
)

tk.Label(
    diagram_panel,
    text="2. LIVE STATE TRANSITION DIAGRAM",
    font=("Segoe UI", 12, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", padx=16, pady=(12, 2))

tk.Label(
    diagram_panel,
    text="Active state is highlighted",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=PANEL
).pack(anchor="w", padx=16)

diagram_canvas = tk.Canvas(
    diagram_panel,
    width=600,
    height=430,
    bg=PANEL,
    highlightthickness=0
)
diagram_canvas.pack(fill="both", expand=True, padx=5, pady=5)

# =========================================================
# SYSTEM OUTPUT
# =========================================================

output_panel = tk.Frame(root, bg=PANEL)
output_panel.pack(fill="x", padx=24, pady=(8, 16))

tk.Label(
    output_panel,
    text="3. DFA EXECUTION / SYSTEM OUTPUT",
    font=("Segoe UI", 11, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", padx=14, pady=(10, 4))

transition_label = tk.Label(
    output_panel,
    text="δ(IDLE, start) → IDLE",
    font=("Consolas", 10, "bold"),
    fg=TEAL,
    bg=PANEL
)
transition_label.pack(anchor="w", padx=14, pady=3)

log_box = tk.Text(
    output_panel,
    height=5,
    bg="#080f1c",
    fg="#a7f3d0",
    insertbackground=WHITE,
    font=("Consolas", 9),
    relief="flat",
    wrap="word"
)
log_box.pack(fill="x", padx=12, pady=(4, 12))

log_box.config(state="disabled")

# =========================================================
# LOGGING
# =========================================================

def log_message(message):

    log_box.config(state="normal")

    log_box.insert(
        tk.END,
        "> " + message + "\n"
    )

    log_box.see(tk.END)

    log_box.config(state="disabled")


# =========================================================
# DRAW ELEVATOR MODEL
# =========================================================

def draw_elevator():

    model_canvas.delete("all")

    # Shaft
    model_canvas.create_rectangle(
        125, 55,
        280, 385,
        fill="#0b1728",
        outline=LINE,
        width=3
    )

    # Floor labels and lines
    for floor in [1, 2, 3]:

        y = floor_y[floor]

        model_canvas.create_text(
            65,
            y,
            text=f"FLOOR {floor}",
            fill=MUTED,
            font=("Segoe UI", 10, "bold")
        )

        model_canvas.create_line(
            125,
            y + 35,
            280,
            y + 35,
            fill=LINE,
            width=2
        )

        # Floor indicator
        if floor == current_floor:
            light_color = BLUE
        elif floor == target_floor and state != IDLE:
            light_color = YELLOW
        else:
            light_color = "#334155"

        model_canvas.create_oval(
            320,
            y - 8,
            336,
            y + 8,
            fill=light_color,
            outline=""
        )

    # Destination marker
    if state != IDLE:

        model_canvas.create_text(
            365,
            floor_y[target_floor],
            text="◀ DEST",
            fill=YELLOW,
            font=("Segoe UI", 9, "bold")
        )

    # Cabin coordinates
    cabin_top = current_y - 30
    cabin_bottom = current_y + 30

    # Cabin body
    model_canvas.create_rectangle(
        150,
        cabin_top,
        255,
        cabin_bottom,
        fill="#0ea5e9",
        outline="#7dd3fc",
        width=3
    )

    # Cabin interior
    model_canvas.create_rectangle(
        157,
        cabin_top + 7,
        248,
        cabin_bottom - 7,
        fill="#164e63",
        outline=""
    )

    # Door panels
    shift = door_fraction * 22

    model_canvas.create_rectangle(
        158 - shift,
        cabin_top + 8,
        202 - shift,
        cabin_bottom - 8,
        fill="#bae6fd",
        outline="#e0f2fe",
        width=2
    )

    model_canvas.create_rectangle(
        202 + shift,
        cabin_top + 8,
        247 + shift,
        cabin_bottom - 8,
        fill="#bae6fd",
        outline="#e0f2fe",
        width=2
    )

    # Cabin floor text
    if state in [UP, DOWN]:
        cabin_text = f"{current_floor} → {target_floor}"
    else:
        cabin_text = f"FLOOR {current_floor}"

    model_canvas.create_text(
        202,
        current_y,
        text=cabin_text,
        fill="#082f49",
        font=("Segoe UI", 10, "bold")
    )

    # Movement direction
    if state == UP:
        model_canvas.create_text(
            202,
            cabin_top - 15,
            text="↑ MOVING UP",
            fill=BLUE,
            font=("Segoe UI", 10, "bold")
        )

    elif state == DOWN:
        model_canvas.create_text(
            202,
            cabin_top - 15,
            text="↓ MOVING DOWN",
            fill=BLUE,
            font=("Segoe UI", 10, "bold")
        )

    elif state == DOOR:
        model_canvas.create_text(
            202,
            cabin_top - 15,
            text="DOOR OPEN",
            fill=GREEN,
            font=("Segoe UI", 10, "bold")
        )


# =========================================================
# DRAW STATE TRANSITION DIAGRAM
# =========================================================

def draw_diagram():

    diagram_canvas.delete("all")

    # State node positions
    nodes = {
        IDLE: (90, 125),
        UP: (280, 75),
        DOWN: (280, 210),
        DOOR: (490, 125)
    }

    # Transition arrows
    transitions = [
        (IDLE, UP, "higher floor"),
        (IDLE, DOWN, "lower floor"),
        (IDLE, DOOR, "same floor"),
        (UP, DOOR, "destination reached"),
        (DOWN, DOOR, "destination reached"),
        (DOOR, IDLE, "timer complete")
    ]

    # Draw arrows first
    for start, end, label in transitions:

        x1, y1 = nodes[start]
        x2, y2 = nodes[end]

        # Adjust arrow endpoints around nodes
        if start == IDLE and end == UP:
            coords = (x1 + 35, y1 - 15, x2 - 35, y2 - 10)

        elif start == IDLE and end == DOWN:
            coords = (x1 + 35, y1 + 15, x2 - 35, y2 + 10)

        elif start == IDLE and end == DOOR:
            coords = (x1 + 35, y1, x2 - 35, y2)

        elif start == UP and end == DOOR:
            coords = (x1 + 35, y1 + 5, x2 - 35, y2 - 10)

        elif start == DOWN and end == DOOR:
            coords = (x1 + 35, y1 - 5, x2 - 35, y2 + 10)

        else:
            coords = (x1 - 35, y1 + 25, x2 - 35, y2 + 25)

        diagram_canvas.create_line(
            *coords,
            fill="#64748b",
            width=2,
            arrow=tk.LAST,
            smooth=True
        )

        # Transition label
        mx = (coords[0] + coords[2]) / 2
        my = (coords[1] + coords[3]) / 2

        diagram_canvas.create_text(
            mx,
            my - 12,
            text=label,
            fill=MUTED,
            font=("Segoe UI", 8),
            width=130
        )

    # Draw state nodes
    for node, (x, y) in nodes.items():

        if node == state:
            fill_color = "#0e7490"
            outline_color = TEAL
            text_color = WHITE
            width = 4

        else:
            fill_color = "#22334d"
            outline_color = "#64748b"
            text_color = WHITE
            width = 2

        diagram_canvas.create_oval(
            x - 42,
            y - 27,
            x + 42,
            y + 27,
            fill=fill_color,
            outline=outline_color,
            width=width
        )

        diagram_canvas.create_text(
            x,
            y,
            text=node,
            fill=text_color,
            font=("Segoe UI", 8, "bold"),
            width=75
        )

    # Initial state arrow
    diagram_canvas.create_line(
        20, 125,
        48, 125,
        fill=WHITE,
        width=2,
        arrow=tk.LAST
    )

    diagram_canvas.create_text(
        25,
        105,
        text="START",
        fill=MUTED,
        font=("Segoe UI", 8)
    )

    # Legend
    diagram_canvas.create_text(
        300,
        320,
        text="Blue/Teal = Active state",
        fill=TEAL,
        font=("Segoe UI", 9, "bold")
    )

    diagram_canvas.create_text(
        300,
        345,
        text="Arrows = State transitions",
        fill=MUTED,
        font=("Segoe UI", 9)
    )

    diagram_canvas.create_text(
        300,
        370,
        text="Inputs: Floor 1, Floor 2, Floor 3",
        fill=MUTED,
        font=("Segoe UI", 9)
    )


# =========================================================
# UPDATE DASHBOARD
# =========================================================

def update_dashboard():

    if state in [UP, DOWN]:

        floor_status.config(
            text=f"FLOOR {current_floor} → {target_floor}"
        )

    else:

        floor_status.config(
            text=f"FLOOR {current_floor}"
        )

    state_status.config(text=state)

    if state == IDLE:
        state_status.config(fg=GREEN)

    elif state == DOOR:
        state_status.config(fg=YELLOW)

    else:
        state_status.config(fg=BLUE)

    if state == IDLE:
        destination_status.config(text="NONE")
    else:
        destination_status.config(
            text=f"FLOOR {target_floor}"
        )

    if state == DOOR:
        door_status.config(
            text="OPEN",
            fg=GREEN
        )
    else:
        door_status.config(
            text="CLOSED",
            fg=WHITE
        )

    draw_elevator()
    draw_diagram()


# =========================================================
# STATE TRANSITION FUNCTION
# =========================================================

def change_state(new_state, input_symbol):

    global previous_state
    global state
    global last_transition

    previous_state = state
    state = new_state

    last_transition = (
        f"δ({previous_state}, {input_symbol}) → {new_state}"
    )

    transition_label.config(
        text=last_transition
    )

    log_message(
        f"State transition: {previous_state} → {new_state}"
    )

    update_dashboard()


# =========================================================
# REQUEST PROCESSING
# =========================================================

def request_floor(floor):

    global target_floor
    global current_input
    global movement_start_y
    global movement_end_y

    # Validate input
    if floor not in [1, 2, 3]:

        log_message(
            "Request REJECTED: Invalid floor"
        )

        transition_label.config(
            text="Input rejected: floor must be 1, 2 or 3"
        )

        return

    # Reject request if busy
    if state != IDLE:

        log_message(
            "Request REJECTED: Elevator is busy"
        )

        transition_label.config(
            text=f"δ({state}, Floor {floor}) → REJECT"
        )

        return

    current_input = f"Floor {floor}"
    target_floor = floor

    log_message(
        f"Input received: Floor {floor}"
    )

    log_message(
        f"Request ACCEPTED: Floor {floor}"
    )

    movement_start_y = current_y
    movement_end_y = floor_y[target_floor]

    # Same floor
    if floor == current_floor:

        change_state(
            DOOR,
            current_input
        )

        log_message(
            "Elevator already at selected floor"
        )

        animate_door_open(0)

    # Upward movement
    elif floor > current_floor:

        change_state(
            UP,
            current_input
        )

        progress["value"] = 0

        move_elevator()

    # Downward movement
    else:

        change_state(
            DOWN,
            current_input
        )

        progress["value"] = 0

        move_elevator()


# =========================================================
# ELEVATOR MOVEMENT
# =========================================================

def move_elevator():

    global current_y
    global current_floor

    destination_y = floor_y[target_floor]

    if state == UP:

        current_y -= movement_speed

        if current_y <= destination_y:
            current_y = destination_y

    elif state == DOWN:

        current_y += movement_speed

        if current_y >= destination_y:
            current_y = destination_y

    # Update progress
    total_distance = abs(
        movement_end_y - movement_start_y
    )

    travelled = abs(
        current_y - movement_start_y
    )

    if total_distance > 0:

        percent = int(
            (travelled / total_distance) * 100
        )

        progress["value"] = min(
            100,
            percent
        )

    draw_elevator()

    # Destination reached
    if current_y == destination_y:

        arrive_at_floor()

    else:

        root.after(
            animation_delay,
            move_elevator
        )


# =========================================================
# ARRIVAL
# =========================================================

def arrive_at_floor():

    global current_floor
    global current_y

    current_floor = target_floor
    current_y = floor_y[current_floor]

    progress["value"] = 100

    log_message(
        f"Destination reached: Floor {current_floor}"
    )

    change_state(
        DOOR,
        "destination reached"
    )

    animate_door_open(0)


# =========================================================
# DOOR ANIMATION
# =========================================================

def animate_door_open(step):

    global door_fraction

    if step <= 5:

        door_fraction = step / 5

        door_status.config(
            text="OPENING",
            fg=GREEN
        )

        draw_elevator()

        root.after(
            60,
            lambda: animate_door_open(step + 1)
        )

    else:

        door_fraction = 1

        door_status.config(
            text="OPEN",
            fg=GREEN
        )

        draw_elevator()

        log_message("Door OPEN")
        log_message("Request COMPLETED")

        root.after(
            1200,
            lambda: animate_door_close(5)
        )


def animate_door_close(step):

    global door_fraction

    if step >= 0:

        door_fraction = step / 5

        door_status.config(
            text="CLOSING",
            fg=YELLOW
        )

        draw_elevator()

        root.after(
            60,
            lambda: animate_door_close(step - 1)
        )

    else:

        door_fraction = 0

        finish_request()


# =========================================================
# REQUEST COMPLETION
# =========================================================

def finish_request():

    global state

    change_state(
        IDLE,
        "timer complete"
    )

    progress["value"] = 0

    log_message("Door CLOSED")
    log_message("Elevator READY for next request")


# =========================================================
# MANUAL INPUT
# =========================================================

def manual_request():

    value = floor_entry.get().strip()

    try:

        floor = int(value)

        request_floor(floor)

    except ValueError:

        log_message(
            "Request REJECTED: Invalid input"
        )

        transition_label.config(
            text="Input rejected: enter a number"
        )

    floor_entry.delete(0, tk.END)


tk.Button(
    controls,
    text="SUBMIT",
    font=("Segoe UI", 10, "bold"),
    bg=TEAL,
    fg=BG,
    relief="flat",
    cursor="hand2",
    padx=14,
    pady=8,
    command=manual_request
).pack(side="left", padx=5)

# =========================================================
# INITIALIZATION
# =========================================================

draw_elevator()
draw_diagram()
update_dashboard()

log_message("Elevator System Initialized")
log_message("Initial state: IDLE")
log_message("Current floor: 1")
log_message("Select a destination to begin")

root.mainloop()
