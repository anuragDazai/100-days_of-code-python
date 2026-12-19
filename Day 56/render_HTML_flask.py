from flask import Flask, render_template # render_template is a function that enables all the templates methods for to externally get the HTML codes.

# rendering templates instead of raw HTML code means to actually use index.html in the flask and make him fetch that.
# for that to happen the first thing we need to do is make a template directory that's where python will find the template of html

app = Flask(__name__)

# @app.route('/')
# def home():
#     # return "Hello world"
#     return render_template('index.html') # this will render the index.html file in the template folder.

@app.route('/')
def home():
    return render_template('cv.html') 


if __name__ == "__main__":
    app.run(debug=True)
