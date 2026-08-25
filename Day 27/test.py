from tkinter import *

window = Tk()
window.geometry("400x200")

# Top row with 2 columns
label1 = Label(window, text="Top Center", font=("Arial", 14))
label1.grid(row=0, column=0, sticky="n")   # sticky n = center top

label2 = Label(window, text="Top Right", font=("Arial", 14))
label2.grid(row=0, column=1, sticky="ne")  # sticky ne = top-right

# Make columns adjust properly
window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)

window.mainloop()
