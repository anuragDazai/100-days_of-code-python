from tkinter import *
import requests


def get_quote():
    '''As this function called it fetches a new quote and updates the quote on the canvas, using itenconfig.'''
    response = requests.get("https://api.kanye.rest")
    response.raise_for_status() # This line checks if the HTTP request was successful. If the request was not successful (e.g., if the server returned an error status code), this line will raise an HTTPError exception, which can be caught and handled in the code to prevent the program from crashing.
    data = response.json()
    quote = data["quote"]
    canvas.itemconfig(quote_text, text=quote) # This line updates the text of the quote_text item on the canvas with the new quote retrieved from the API. The itemconfig method is used to change the properties of an existing item on the canvas, in this case, we are changing the text property to display the new quote.


window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=700, height=800, )
background_img = PhotoImage(file="Day 33\\Kyne_quotes\\background.png")
bg_big = background_img.zoom(2) # This line creates a new image by zooming in on the original background image. The zoom method is used to increase the size of the image by a factor of 2, effectively doubling its dimensions. The resulting larger image is stored in the variable bg_big.
canvas.create_image(350, 400, image=bg_big)
quote_text = canvas.create_text(350, 400, text="Kanye Quote Goes HERE", width=350, font=("Arial", 30, "bold"), fill="white")
canvas.grid(row=0, column=0)

kanye_img = PhotoImage(file="Day 33\\Kyne_quotes\\kanye.png")
kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote) # evertime we click on the button it initiates the get_quote function which makes a request to the API and updates the quote on the canvas with the new quote from the API.
kanye_button.grid(row=1, column=0)



window.mainloop()