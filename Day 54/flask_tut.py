# ============================================================
# DAY 54 - GETTING STARTED WITH FLASK
# ============================================================

# Topics covered:
# 1. What is Flask?
# 2. Library vs Framework
# 3. How Flask works
# 4. Reading documentation
# 5. Creating a minimal Flask application
# 6. Avoiding module/file naming conflicts
# 7. Installing Python packages with pip
# 8. Setting the FLASK_APP environment variable
# 9. Running a Flask development server
# 10. Localhost / local server
# 11. Stopping the Flask server


# ============================================================
# 1. WHAT IS FLASK?
# ============================================================

# Flask is a lightweight Python web framework used to build
# web applications and backend servers.

# It provides tools that make web development easier so that
# we don't have to build everything from scratch.


# ============================================================
# 2. LIBRARY VS FRAMEWORK
# ============================================================

# LIBRARY:
# --------
# A library contains pre-written code that WE call whenever
# we need some functionality.

# Example:
#
# import requests
#
# requests.get("https://example.com")
#
# Here:
#
# OUR CODE
#    |
#    | calls
#    v
# LIBRARY
#
# We control when the library runs.


# FRAMEWORK:
# ----------
# A framework provides an architecture/rules that our program
# follows.

# We define our code in the way expected by the framework,
# and the FRAMEWORK calls our code when the appropriate event
# happens.

# FRAMEWORK
#     |
#     | calls
#     v
# OUR CODE


# Simple way to remember:
#
# Library   -> We call the library.
# Framework -> The framework calls our code.
#
# This concept is often called:
# "Inversion of Control"


# ============================================================
# 3. HOW FLASK WORKS
# ============================================================

# With Flask, we define what should happen when a user visits
# a particular URL.

# Example concept:
#
# User visits:
#
# http://localhost:5000/
#
#        |
#        v
#
# Flask receives the request
#
#        |
#        v
#
# Flask finds the Python function connected to "/"
#
#        |
#        v
#
# Flask calls that function
#
#        |
#        v
#
# Function returns:
#
# "Hello, World!"
#
#        |
#        v
#
# Browser displays the response


# ============================================================
# 4. DOCUMENTATION
# ============================================================

# When learning a new library, framework, or technology,
# reading its official documentation is an important developer
# skill.

# Documentation usually explains:
#
# - Installation
# - Basic setup
# - Available functions
# - Configuration
# - Examples
# - Best practices

# Flask documentation provides a "Quickstart" showing how to
# create a minimal Flask application.


# ============================================================
# 5. MINIMAL FLASK APPLICATION
# ============================================================

# A basic Flask application looks conceptually like this:


# from flask import Flask
#
# app = Flask(__name__)
#
#
# @app.route("/")
# def hello_world():
#     return "Hello, World!"


# NOTE:
# The detailed meaning of @app.route() and decorators will be
# covered separately.


# Basic flow:
#
# Browser requests "/"
#
#       |
#       v
#
# Flask
#
#       |
#       v
#
# @app.route("/")
#
#       |
#       v
#
# hello_world()
#
#       |
#       v
#
# return "Hello, World!"
#
#       |
#       v
#
# Browser displays Hello, World!


# ============================================================
# 6. DON'T NAME YOUR FILE THE SAME AS A MODULE
# ============================================================

# Avoid naming your Python file after a library/module that
# you're importing.

# BAD EXAMPLE:
#
# File name:
# requests.py
#
# Code:
#
# import requests
# requests.get(...)
#
# Python may import your own requests.py file instead of the
# actual installed requests package.


# This can cause confusing errors such as:
#
# AttributeError:
# module 'requests' has no attribute 'get'


# Better file names:
#
# main.py
# server.py
# hello.py
# app.py


# General rule:
#
# YOUR FILE NAME != IMPORTED MODULE NAME


# ============================================================
# 7. INSTALLING FLASK
# ============================================================

# Python packages can be installed using pip.

# pip is Python's package installer.

# Packages are commonly downloaded from PyPI
# (Python Package Index).


# Terminal command:
#
# pip install Flask


# General structure:
#
# pip install <package_name>


# Examples:
#
# pip install Flask
# pip install requests
# pip install selenium


# IDEs such as PyCharm may also provide graphical ways to
# install packages.


# ============================================================
# 8. ENVIRONMENT VARIABLES AND FLASK_APP
# ============================================================

# In the workflow shown in this lecture, Flask needs to know
# which Python file contains the Flask application.

# Example file:
#
# hello.py


# An environment variable called FLASK_APP can be used to
# specify the application file.


# macOS/Linux:
#
# export FLASK_APP=hello.py


# Windows Command Prompt:
#
# set FLASK_APP=hello.py


# Concept:
#
# FLASK_APP
#     |
#     v
# "Which file contains my Flask application?"
#     |
#     v
# hello.py


# NOTE:
# Modern Flask versions also support commands such as:
#
# flask --app hello run
#
# So manually setting FLASK_APP is not always necessary.


# ============================================================
# 9. RUNNING THE FLASK SERVER
# ============================================================

# After Flask knows where the application is, the development
# server can be started.

# Command:
#
# flask run


# Concept:
#
# hello.py
#    |
#    v
# Flask Application
#    |
#    v
# flask run
#    |
#    v
# Development Server Starts
#    |
#    v
# Waits for HTTP Requests


# ============================================================
# 10. DEVELOPMENT SERVER
# ============================================================

# Flask's built-in server is intended for DEVELOPMENT.

# It allows us to:
#
# - Test our application
# - Debug our code
# - Develop locally
#
# It should not normally be used directly as a production
# server for a real public application.


# ============================================================
# 11. LOCALHOST / LOCAL SERVER
# ============================================================

# When Flask runs locally, the website is being served from
# your own computer.

# A typical address is:
#
# http://127.0.0.1:5000
#
# or:
#
# http://localhost:5000


# 127.0.0.1 is the IPv4 loopback address.
#
# It refers back to:
#
# "This computer"


# Concept:
#
# Browser
#    |
#    | HTTP Request
#    v
#
# localhost:5000
#    |
#    v
#
# Flask Server
# Running on YOUR computer
#    |
#    v
#
# Python Function
#    |
#    v
#
# HTTP Response
#    |
#    v
#
# Browser


# ============================================================
# 12. WHAT DOES PORT 5000 MEAN?
# ============================================================

# Remember:
#
# IP Address -> Identifies the network interface/host.
#
# Port       -> Identifies the application/service receiving
#               the network traffic.


# Example:
#
# 127.0.0.1:5000
#
#      |       |
#      |       +---- Port used by the Flask development server
#      |
#      +------------ Local computer


# So the browser is essentially communicating with the Flask
# server listening on port 5000 of your own computer.


# ============================================================
# 13. REQUEST AND RESPONSE
# ============================================================

# When you visit:
#
# http://127.0.0.1:5000/
#
# The browser sends an HTTP request.


# Browser
#
#    |
#    | GET /
#    v
#
# Flask Server
#
#    |
#    | Finds matching route
#    v
#
# Python Function
#
#    |
#    | Returns response
#    v
#
# Flask
#
#    |
#    v
#
# Browser


# Example response:
#
# "Hello, World!"


# Flask sends a valid HTTP response to the browser.
# The browser then displays the returned content.


# ============================================================
# 14. ROUTES
# ============================================================

# "/" represents the HOME or ROOT route of a website.

# Example:
#
# http://127.0.0.1:5000/
#                       ^
#                       |
#                     Root Route


# Different routes can represent different pages/resources:
#
# /           -> Home
# /about      -> About
# /contact    -> Contact
# /profile    -> Profile


# Flask allows Python functions to be connected to these
# different URL routes.


# ============================================================
# 15. STOPPING THE SERVER
# ============================================================

# When Flask is running, the program continues waiting for
# incoming requests.

# To stop the development server in the terminal:
#
# CTRL + C


# This terminates the running Flask process.


# If you don't stop the previous server and try to start
# another server using the same IP address and port, you may
# receive an error because that port is already in use.


# Example:
#
# Flask Server 1
#      |
#      v
# Port 5000
#      ^
#      |
# Flask Server 2 tries to use Port 5000
#
# ERROR:
# Port already in use


# ============================================================
# 16. COMMAND LINE / TERMINAL
# ============================================================

# The terminal allows developers to interact with the computer
# using text commands.

# In this lesson it was used to:
#
# - Install Flask
#
#   pip install Flask
#
#
# - Set environment variables
#
#   set FLASK_APP=hello.py
#
#
# - Start Flask
#
#   flask run
#
#
# - Stop Flask
#
#   CTRL + C


# The command line can also be used to:
#
# - Create folders
# - Create files
# - Move files
# - Delete files
# - Run programs
# - Install packages
# - Manage development tools


# ============================================================
# COMPLETE FLASK WORKFLOW
# ============================================================

# Install Flask
#
#      |
#      v
#
# Create Python File
# hello.py
#
#      |
#      v
#
# Create Flask Application
#
#      |
#      v
#
# Define Route
# "/"
#
#      |
#      v
#
# Define Python Function
#
#      |
#      v
#
# Start Flask Server
#
#      |
#      v
#
# Visit localhost:5000
#
#      |
#      v
#
# Browser Sends Request
#
#      |
#      v
#
# Flask Matches Route
#
#      |
#      v
#
# Flask Calls Python Function
#
#      |
#      v
#
# Function Returns Response
#
#      |
#      v
#
# Browser Displays Result


# ============================================================
# CORE IDEAS TO REMEMBER
# ============================================================

# 1. Flask is a lightweight Python web framework.
#
# 2. With a library, YOUR code generally calls the library.
#
# 3. With a framework, the framework controls the application
#    flow and calls YOUR code at appropriate times.
#
# 4. Don't name your Python file after an imported module.
#
# 5. pip is used to install Python packages.
#
# 6. Flask runs a development server that listens for incoming
#    HTTP requests.
#
# 7. localhost / 127.0.0.1 refers to your own computer.
#
# 8. Port 5000 commonly identifies the Flask development
#    server process.
#
# 9. A Flask route connects a URL path to Python code.
#
# 10. When a client visits a route, Flask runs the associated
#     function and sends its return value as part of the HTTP
#     response.
#
# 11. CTRL + C stops the running Flask development server.


# ============================================================
# ONE-LINE SUMMARY
# ============================================================

# Flask is a Python web framework where we define routes and
# functions according to Flask's architecture; when a client
# sends a request to our server, Flask matches the requested
# URL to the appropriate function, calls our code, and returns
# the resulting response to the client.