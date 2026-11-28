import math
import tkinter as tk
import os

cx = 250
cy = 250
start_angle = 0


root = tk.Tk()
root.title("Gear")
root.geometry("1000x1000")
root.configure(background="white")


canvas = tk.Canvas(root, width=500, height=500)
canvas.configure(background="white")
canvas.pack()

N_label = tk.Label(root, text="Number of teeth")
N_label.pack(pady=5)

N_slider = tk.Scale(root, from_=6, to=30, orient=tk.HORIZONTAL, length="200")
N_slider.configure(background="white")
N_slider.pack(pady=5)


speed_label = tk.Label(root, text="Rotation speed")
speed_label.pack(pady=5)

speed_slider = tk.Scale(root, from_=1, to=5, orient=tk.HORIZONTAL, length="200")
speed_slider.configure(background="white")
speed_slider.pack(pady=5)

innerCircle_label = tk.Label(root, text="Gear size")
innerCircle_label.pack(pady=5)

innerCircle_slider = tk.Scale(root, from_=80, to=150, orient=tk.HORIZONTAL, length="200")
innerCircle_slider.configure(background="white")
innerCircle_slider.pack(pady=5)

toothLength_label = tk.Label(root, text="Tooth length")
toothLength_label.pack(pady=5)

toothLength_slider = tk.Scale(root, from_=10, to=40, orient=tk.HORIZONTAL, length="200")
toothLength_slider.configure(background="white")
toothLength_slider.pack(pady=5)


latest_points = []


def make_gear():
    global start_angle
    global latest_points
    canvas.delete("all")

    points = []
    points_small = []

    cx = 250
    cy = 250
    tooth_len = int(toothLength_slider.get())
    inner = int(innerCircle_slider.get())
    outer = int(innerCircle_slider.get() + tooth_len)
    N = int(N_slider.get())



    points, hole = calc_gear(cx, cy, N, start_angle, inner, outer)

    canvas.create_polygon(points, fill="grey", outline="black")
    canvas.create_polygon(hole, fill="white", outline="black")



    speed = int(speed_slider.get())
    start_angle += speed
    root.after(20, make_gear)
    latest_points = (points, hole)



def calc_gear(cx, cy, teeth, current_angle, inner_radius, outer_radius):
    points = []
    points_small = []
    global latest_points
    for step in range(teeth * 4):
        angle = current_angle + (step * (360 / (teeth * 4)))
        rad = math.radians(angle)
        remainder = step % 4
        if remainder < 2:
            r = int(inner_radius)
        elif remainder < 4:
            r = int(outer_radius)
        r_small = 10
        x = cx + r * math.cos(rad)
        y = cy + r * math.sin(rad)
        x_small = cx + r_small * math.cos(rad)
        y_small = cy + r_small * math.sin(rad)
        points.append((x, y))
        points_small.append((x_small, y_small))
        latest_points = (points, points_small)
    return points, points_small



home = os.path.expanduser("~")
file_path = os.path.join(home, "Documents", "Gear.svg")


def export_as_svg():
    gear_points, hole_points = latest_points

    points_str = ""
    for x, y in gear_points:
        points_str += f" {x},{y}"

    hole_str = ""
    for x, y in hole_points:
        hole_str += f" {x},{y}"

    with open(file_path, "w") as file:
        file.write(
            '<svg xmlns="http://www.w3.org/2000/svg" width="500" height="500">\n'
            f'  <polygon points="{points_str}" fill="grey" stroke="black" />\n'
            f'  <polygon points="{hole_str}" fill="white" stroke="black" />\n'
            '</svg>\n'
        )


export_btn = tk.Button(root, text="Export", command=export_as_svg)
export_btn.pack(anchor="w", ipadx=50, padx=(750, 0))

make_gear()

root.mainloop()