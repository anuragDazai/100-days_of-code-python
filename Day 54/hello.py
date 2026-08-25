from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/about")
def about():
    return "<h1>About Me!</h1>"

@app.route("/user/<name>")
def user(name):
    return f"<h1>Hello {name}!</h1>"

# if __name__ == "__main__":
#     app.run(debug=True)