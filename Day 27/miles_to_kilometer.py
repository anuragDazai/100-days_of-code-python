from tkinter import *

Root = Tk()
Root.title('Conversion')
# Root.minsize(width = 250, height = 200)
Root.config(padx = 10, pady = 10)


input = Entry(width=8)
input.grid(column=1, row = 0)
km = Label(text = "Miles")
km.grid(column=2, row = 0)

label =  Label(text = f"Conversion to kilometers: ")
label.grid(column=1, row = 1)

def conversion():
    value = float(input.get())
    value *= 1.60934
    label.config(text = f"Conversion to kilometers: {(value)} km")
    

button =  Button(text = 'Convert', command = conversion)
button.grid(column=1, row = 2)

Root.mainloop()