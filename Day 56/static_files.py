from flask import Flask, render_template

app = Flask(__name__)

# for any static files like images, css, js files we need to create a static folder in the same directory as the python file and then we can access those files using the url_for method.
# and when we add the path to the HTML and run the server, it will automatically fetch the static files from the static folder.

@app.route('/')
def home():
    return render_template('cv.html') 

# !note: chrome cache issue: if you are not able to see the changes in the static files like css, js, images etc. then you can try to clear the cache of the browser or you can try to open the website in incognito mode. because chrome caches the static files and it will keep useing that cached version of the static files to get rid of them use hard refresh (ctrl + shift + r) or clear the cache of the browser. 
if __name__ == "__main__":
    app.run(debug=True)
