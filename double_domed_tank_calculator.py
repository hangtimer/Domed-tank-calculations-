import tkinter as tk
from tkinter import messagebox
import math

# ── geometry helpers ──────────────────────────────────────────────────────────
def compute(H, D):
    """
    Double-domed (hemispherical-ended) tank:
        H  = total height  (inches)  = cylinder_height + 2 * dome_radius
        D  = diameter      (inches)  → dome_radius = D / 2
        cyl_height = H - D
    """
    r           = D / 2.0
    cyl_height  = H - D          # sidewall / cylinder length

    # --- Volume (cubic inches → cubic feet) ---
    vol_cylinder = math.pi * r**2 * cyl_height
    vol_sphere   = (4.0 / 3.0) * math.pi * r**3   # two hemispheres = 1 sphere
    total_vol_ft3 = (vol_cylinder + vol_sphere) / 1728.0

    # --- Surface area (square inches → square feet) ---
    area_cylinder = 2.0 * math.pi * r * cyl_height   # lateral wall
    area_sphere   = 4.0 * math.pi * r**2              # two hemispherical domes
    total_area_ft2 = (area_cylinder + area_sphere) / 144.0

    return cyl_height, total_vol_ft3, total_area_ft2


# ── UI callbacks ──────────────────────────────────────────────────────────────
def calculate():
    try:
        H = float(entry_H.get())
        D = float(entry_D.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for H and D.")
        return

    if H <= 0 or D <= 0:
        messagebox.showerror("Input Error", "Height and Diameter must be positive numbers.")
        return
    if D >= H:
        messagebox.showerror("Input Error",
                             "Height H must be greater than Diameter D.\n"
                             "(H = cylinder height + two dome radii = cylinder + D)")
        return

    sidewall, vol, area = compute(H, D)

    lbl_sidewall.config(text=f"{sidewall:.4f} in")
    lbl_volume.config(  text=f"{vol:.4f} ft³")
    lbl_area.config(    text=f"{area:.4f} ft²")


def clear_fields():
    entry_H.delete(0, tk.END)
    entry_D.delete(0, tk.END)
    lbl_sidewall.config(text="—")
    lbl_volume.config(  text="—")
    lbl_area.config(    text="—")
    entry_H.focus()


# ── colour palette ─────────────────────────────────────────────────────────────
BG        = "#1a1a2e"
FRAME_BG  = "#16213e"
ACCENT    = "#0f3460"
TEXT      = "#e0e0e0"
MUTED     = "#888888"
HIGHLIGHT = "#e94560"
RESULT_FG = "#00d4ff"

F_TITLE  = ("Helvetica", 15, "bold")
F_LABEL  = ("Helvetica", 11)
F_NOTE   = ("Helvetica",  9, "italic")
F_RESULT = ("Helvetica", 11, "bold")
F_BTN    = ("Helvetica", 12, "bold")

# ── window ─────────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Double Domed Tank Calculator")
root.resizable(False, False)
root.configure(bg=BG)

# ── title ──────────────────────────────────────────────────────────────────────
tk.Label(root,
         text="Double Domed Tank Calculator",
         font=F_TITLE, bg=BG, fg=HIGHLIGHT).pack(pady=(16, 4))

tk.Label(root,
         text="Hemispherical-ended cylindrical tank",
         font=F_NOTE, bg=BG, fg=MUTED).pack(pady=(0, 10))

# ── input frame ───────────────────────────────────────────────────────────────
def section(parent, heading):
    f = tk.Frame(parent, bg=FRAME_BG, relief="ridge", bd=2)
    f.pack(padx=18, pady=6, fill="x")
    tk.Label(f, text=heading, font=("Helvetica", 10, "bold"),
             bg=FRAME_BG, fg=HIGHLIGHT).pack(anchor="w", padx=10, pady=(7, 3))
    return f

def input_row(parent, label, var_name):
    row = tk.Frame(parent, bg=FRAME_BG)
    row.pack(fill="x", padx=10, pady=3)
    tk.Label(row, text=label, font=F_LABEL, bg=FRAME_BG, fg=TEXT,
             width=26, anchor="w").pack(side="left")
    e = tk.Entry(row, font=F_LABEL, width=12, bg=ACCENT, fg=TEXT,
                 insertbackground=TEXT, relief="flat", bd=4)
    e.pack(side="left")
    return e

def result_row(parent, label):
    row = tk.Frame(parent, bg=FRAME_BG)
    row.pack(fill="x", padx=10, pady=4)
    tk.Label(row, text=label, font=F_LABEL, bg=FRAME_BG, fg=TEXT,
             width=28, anchor="w").pack(side="left")
    lbl = tk.Label(row, text="—", font=F_RESULT, bg=FRAME_BG, fg=RESULT_FG,
                   width=16, anchor="w")
    lbl.pack(side="left")
    return lbl

# inputs
in_frame = section(root, "Inputs")
entry_H  = input_row(in_frame, "Total Height  H  (inches):", "H")
entry_D  = input_row(in_frame, "Diameter      D  (inches):", "D")
tk.Label(in_frame,
         text="Where  H = cylinder height + 2 × dome radius  (dome radius = D/2)",
         font=F_NOTE, bg=FRAME_BG, fg=MUTED).pack(anchor="w", padx=10, pady=(2, 8))

# buttons
btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=8)

tk.Button(btn_frame, text="  Calculate  ", command=calculate,
          font=F_BTN, bg=HIGHLIGHT, fg="white",
          relief="flat", padx=12, pady=6, cursor="hand2").pack(side="left", padx=6)

tk.Button(btn_frame, text="  Clear  ", command=clear_fields,
          font=F_BTN, bg=ACCENT, fg=TEXT,
          relief="flat", padx=12, pady=6, cursor="hand2").pack(side="left", padx=6)

# results
res_frame    = section(root, "Results")
lbl_sidewall = result_row(res_frame, "Sidewall Length (cylinder):")
lbl_volume   = result_row(res_frame, "Total Volume:")
lbl_area     = result_row(res_frame, "Total Surface Area:")

tk.Label(res_frame, text="", bg=FRAME_BG).pack(pady=2)

# ── footer ─────────────────────────────────────────────────────────────────────
tk.Label(root, text="Volume: cylinder + sphere  |  Surface: lateral wall + two domes",
         font=F_NOTE, bg=BG, fg=MUTED).pack(pady=(4, 14))

entry_H.focus()
root.mainloop()
