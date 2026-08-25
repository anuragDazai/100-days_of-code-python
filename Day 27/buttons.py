from tkinter import *

window = Tk()
window.title('My first GUI')
window.minsize(width=600, height=400)


my_label  = Label(text='Hello World!', font = ('Arial Bold', 20))
my_label.pack()

my_label["text"] = "New text" # we can change the text as if it's a dictionary variable like this!
my_label.config (text= "Second new text") # we can use config method too to change the value.

# to input something in the screen.
input = Entry(width=10) # we can use an entry like this:
input.pack()
value = input.get() # to get the value of what user typed in our entry widget. | But here it'll do nothing cuz as we run the code this line automatically executed wihtout user writing anything in our screen because user didn't type anything in the text box|


def  my_click(): # a function that will be called when user click on our button widget 
    value = input.get()
    print("You've just clicked me!")
    my_label.config(text=value)

button = Button(text= 'Click Me!', command= my_click)
button.pack()






window.mainloop()