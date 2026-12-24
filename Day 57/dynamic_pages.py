from flask import Flask, render_template

# Jinja is a templating language: you write HTML with placeholders ({{ }}, {% %}) and jinja would simply use those placehoders and run the python there.
# that Jinja fills using variables passed from Flask, returning plain HTML to the browser.

app = Flask(__name__)

@app.route('/')
def main():
    return render_template('index.html')    # inside HTML file we can use python code inside placeholder {{}}.

if __name__ == '__main__':
    app.run(debug=True)