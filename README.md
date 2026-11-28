# Parametric Gear Generator & SVG Exporter

A lightweight, zero-dependency Python desktop application built with Tkinter that procedurally generates animated gears from scratch using trigonometry and exports CAD-ready `.svg` vector files. Works universally across Windows, macOS, and Linux.

## ⚙️ Features
* **Procedural Gear Geometry:** Generates tooth valleys, outer tips, and central axle holes from scratch using polar-to-Cartesian trigonometry ($x = cx + r\cos\theta$, $y = cy + r\sin\theta$) without external graphics or CAD libraries.
* **Live Interactive Controls:** Real-time Tkinter sliders let you adjust **Number of Teeth** (6–30), **Rotation Speed**, **Gear Size**, and **Tooth Length** on the fly.
* **50 FPS Animation Loop:** Smooth real-time rotation rendered dynamically on a Tkinter canvas.
* **One-Click SVG Export:** Saves the current gear profile and central axle hole directly to your `Documents` folder as a clean, scalable `Gear.svg` file ready for browsers, vector editors, or laser cutting/3D modeling workflows.

## 📐 How It Works

| Parameter / Component | Range / Behavior | Technical Implementation |
| :--- | :--- | :--- |
| **Tooth Profile** | 4 vertices per tooth | Uses modulo-4 step logic (`step % 4 < 2` for inner root radius, `>= 2` for outer tip radius) around $360^\circ$. |
| **Number of Teeth ($N$)** | `6` – `30` teeth | Dynamically recalculates angular step size $\frac{360^\circ}{4N}$ every frame. |
| **Gear Size & Tooth Length** | Inner `80–150 px`, Tooth `10–40 px` | Combines base inner radius with tooth length to define the outer addendum circle plus a `10 px` central bore. |
| **SVG Output** | `~/Documents/Gear.svg` | Serializes outer gear and inner axle polygons into standard W3C SVG XML markup. |

## 🚀 How to Use

### Option 1: Windows Executable (No Python Required)
1. Go to the **Releases** section on the right side of this page.
2. Download **`Gear_Maker.exe`** under **Assets**.
3. Double-click `Gear_Maker.exe` to launch the generator, adjust the sliders, and click **Export** to save `Gear.svg` into your `Documents` folder. *(Note: If Windows SmartScreen appears, click **More info → Run anyway**).*

### Option 2: Run via Python (Windows / macOS / Linux)
*No external libraries required—uses Python's built-in `math`, `tkinter`, and `os` modules.*

1. Clone or download this repository (`Gear_Maker.py`).
2. Run the script using Python 3:
   ```bash
   python Gear_Maker.py
   ```
3. Adjust the sliders to customize your gear, then click **Export** to save `Gear.svg` into your `Documents` folder.

## 🔮 Future Upgrades
* **2-Gear Meshing Simulator:** Adding a second driven gear with automated pitch-radius scaling, phase-offset alignment, and live Gear Ratio / Output RPM readouts.
* **Involute / Trapezoidal Tooth Tapering:** Refining tooth tip geometry for realistic mechanical meshing.

If you have any problems with the script, or any ideas for upgrades, message me so I can implement them.
