from flask import Flask

app = Flask(__name__)

def make_bold(func):
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def italic(func):
    def wrapper(*args, **kwargs):
        return f"<i>{func(*args, **kwargs)}</i>"
    return wrapper

def underline(func): # it recieves the function as the arguments
    def wrapper(*args, **kwargs):
        return f"<u>{func(*args, **kwargs)}</u>"
    return wrapper

@app.route('/')
@make_bold
@italic
@underline # same as underline(make_bold(italic(hello_world)))
def hello_world(): # flask can take HTML code as a string and render it in the browser 
    return 'bye!'

app.run(debug=True)