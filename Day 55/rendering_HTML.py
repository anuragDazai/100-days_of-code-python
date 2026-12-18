from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world(): # flask can take HTML code as a string and render it in the browser
    return '<h1 style="text-align:center" "color:blue">hello world</h1>' \
    '<p>This is a paragraph</p>' \
    '<img src="https://images.unsplash.com/photo-1682685794700-9f8e7d3c1b6e?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8c2NlbmljfGVufDB8fDB8fHww&auto=format&fit=crop&w=500&q=60" alt="scenic image">' \
    '<a href="https://www.google.com">This is a link to Google</a>'

app.run(debug=True)