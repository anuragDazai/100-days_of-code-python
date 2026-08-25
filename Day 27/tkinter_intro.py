import tkinter

window = tkinter.Tk()

window.title('My first GUI')
window.minsize(width=600, height=400)

my_label  = tkinter.Label(text='Hello World!', font = ('Arial Bold', 20))
my_label.pack(expand=True)

window.mainloop()
