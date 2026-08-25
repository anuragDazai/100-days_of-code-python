from tkinter import *

# Create the main window
window = Tk()
window.title("Tkinter Layout Managers")
window.geometry("500x400")  # Set window size (width x height)

# --------------------------
# 1️⃣ PACK() EXAMPLE
# --------------------------

# Create a frame (container) for pack() demo
pack_frame = Frame(window, bd=2, relief="solid")
pack_frame.pack(fill="x", padx=10, pady=5)  # Place frame at top using pack()

Label(pack_frame, text="PACK DEMO", bg="lightblue").pack(fill="x")

# Pack labels inside the frame (top, left, right)
Label(pack_frame, text="Top (default)").pack()  # default is top
Label(pack_frame, text="Left").pack(side="left")
Label(pack_frame, text="Right").pack(side="right")
Label(pack_frame, text="Bottom").pack(side="bottom")

# --------------------------
# 2️⃣ GRID() EXAMPLE
# --------------------------

# Create a frame for grid() demo
grid_frame = Frame(window, bd=2, relief="solid")
grid_frame.pack(fill="x", padx=10, pady=5) # we can use padx and pany to add padding around the components

Label(grid_frame, text="GRID DEMO", bg="lightgreen").grid(row=0, column=0, columnspan=2, sticky="ew")

# Grid places widgets in a table-like structure (row, column)
Label(grid_frame, text="Name:").grid(row=1, column=0, sticky="e", padx=5, pady=2)
Entry(grid_frame).grid(row=1, column=1, sticky="w", padx=5, pady=2)

Label(grid_frame, text="Age:").grid(row=2, column=0, sticky="e", padx=5, pady=2)
Entry(grid_frame).grid(row=2, column=1, sticky="w", padx=5, pady=2)

Button(grid_frame, text="Submit").grid(row=3, column=0, columnspan=2, pady=5)

# --------------------------
# 3️⃣ PLACE() EXAMPLE
# --------------------------

# Create a frame for place() demo
place_frame = Frame(window, bd=2, relief="solid", height=100)
place_frame.pack(fill="x", padx=10, pady=5)

Label(place_frame, text="PLACE DEMO", bg="orange").place(relx=0.5, rely=0, anchor="n")

# Place labels at absolute coordinates inside the frame
Label(place_frame, text="X=30, Y=30").place(x=30, y=30)
Label(place_frame, text="X=200, Y=30").place(x=200, y=30)

# You can also use relative positions (0.0 = left/top, 1.0 = right/bottom)
Label(place_frame, text="Center").place(relx=0.5, rely=0.6, anchor="center")

# --------------------------
# Start the main loop (keeps the window open)
# --------------------------
window.mainloop()
