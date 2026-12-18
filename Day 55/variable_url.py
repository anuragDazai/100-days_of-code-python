import flask

def create_app():
    app = flask.Flask(__name__)

    @app.route("/")
    def home():
        return "Hello"

    @app.route("/username/<name>/1") # <name> is a variable part of the URL that will be passed to the function as an argument, and we can add more to the end of the variable like here '1' present as page refrence
    def show_username(name):
        return f"Hello, {name}!"

    @app.route("/username/<path:username>") # here we can use path: that is a converter that allows us to capture the entire path after /username/ as a single variable, including slashes. This is useful if the username can contain slashes or if we want to capture a more complex path.
    def show_username_path(username):
        return f"Hello, {username}!"

    @app.route("/username/<name>/<int:age>") # we can add multiple variables to a single path, and we can also specify the type of the variable using converters like int: here. This will ensure that the age variable is an integer.
    def show_username_age(name, age):
        return f"Hello, {name}! You are {age} years old."


    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True) # debug will give us a detailed error message on the browser page if something goes wrong. It will also automatically reload the server when we make changes to the code.