from flask import Flask

# ==================== __name__ & FLASK NOTES ====================

# 1. Every Python module (file) has a special variable:
__name__


# 2. If a file is RUN DIRECTLY:
#    python hello.py
#
# Python sets:
__name__ = "__main__"


# 3. If the file is IMPORTED:
#    import hello
#
# Inside hello.py:
__name__ = "hello"


# -------------------- WHY THIS IS USED --------------------

if __name__ == "__main__":
    app.run()

# Means:
# "Only run app.run() if THIS file is the program's entry point."

# Directly running:
# python hello.py
# __name__ == "__main__"  -> True
# app.run() executes


# Importing:
# import hello
# __name__ == "hello"     -> False
# app.run() does NOT execute


# -------------------- FLASK(__name__) --------------------

app = Flask(__name__)

# __name__ gives Flask the module's import name.
# Flask uses it to understand where the application/resources
# such as templates and static files are located.


# -------------------- TWO WAYS TO RUN FLASK --------------------

# METHOD 1:
# python hello.py

if __name__ == "__main__":
    app.run()

# Python runs hello.py directly
# -> __name__ becomes "__main__"
# -> app.run() executes
# -> development server starts


# METHOD 2:
# flask --app hello run

# Flask CLI:
# -> imports the hello module
# -> hello.__name__ is "hello"
# -> finds the Flask app object
# -> Flask CLI starts the development server


# -------------------- KEY IDEA --------------------

# python hello.py
# -> YOU run the Python file
# -> app.run() starts the server

# flask --app hello run
# -> Flask imports your module
# -> Flask finds `app`
# -> Flask CLI starts the server


# MOST IMPORTANT:
# __name__ == "__main__"
# means:
# "This module is being executed as the program's entry point."