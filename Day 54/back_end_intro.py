# ============================================================
# DAY 54 - INTRODUCTION TO BACKEND WEB DEVELOPMENT WITH FLASK
# ============================================================

# Topics covered:
# 1. Frontend vs Backend
# 2. Full-Stack Development
# 3. Web Development Languages
# 4. Frameworks
# 5. Flask vs Django
# 6. Client, Server, and Database
# 7. Request-Response Cycle
# 8. Restaurant Analogy


# ============================================================
# 1. FRONTEND
# ============================================================

# The frontend is the part of a website that the USER sees
# and interacts with in their browser.

# Main frontend technologies:

# HTML       -> Gives the website STRUCTURE and CONTENT.
# CSS        -> Gives the website STYLE and APPEARANCE.
# JavaScript -> Adds INTERACTIVITY and dynamic behavior.

# Example:
# A button displayed on a webpage       -> HTML
# Making the button look beautiful      -> CSS
# Making something happen when clicked  -> JavaScript


# ============================================================
# 2. BACKEND
# ============================================================

# The backend is the part of a web application that works
# behind the scenes.

# It is responsible for things such as:
# - Business logic
# - Calculations
# - Processing requests
# - Authentication
# - Communicating with databases
# - Retrieving and storing data
# - Preparing responses for clients

# Backend languages can include:
# - Python
# - JavaScript
# - Java
# - Ruby
# etc.


# ============================================================
# 3. FULL-STACK DEVELOPMENT
# ============================================================

# Full Stack = Frontend + Backend

# A full-stack developer can work with both:

#           FULL STACK
#          /          \
#         /            \
#    FRONTEND         BACKEND
#       |                |
#   HTML/CSS/JS     Python/Java/etc.
#       |                |
#   User Interface   Server Logic


# ============================================================
# 4. WHAT IS A FRAMEWORK?
# ============================================================

# A framework provides pre-built tools and code for common
# development tasks.

# Instead of building everything from scratch, developers use
# frameworks to speed up development.

# Analogy:
# Instead of reinventing the wheel every time, frameworks
# give you the wheel so you can focus on building the car.

# Frontend frameworks/libraries:
# - React
# - Angular

# Backend frameworks:
# - Flask
# - Django
# - Node.js ecosystem frameworks
# - Bottle
# - CherryPy
# - Pyramid


# ============================================================
# 5. FLASK VS DJANGO
# ============================================================

# Flask:
# - Python web framework
# - Lightweight and flexible
# - Easier for beginners to understand
# - Good for learning backend concepts
# - Useful for small to medium applications

# Django:
# - Python web framework
# - Larger and more feature-rich
# - Provides many features out of the box
# - Commonly used for larger, structured applications

# In this course, Flask is used to introduce Python backend
# web development.


# ============================================================
# 6. THREE IMPORTANT PARTS OF A WEB APPLICATION
# ============================================================

#                 CLIENT
#                   |
#                Request
#                   |
#                   v
#                 SERVER
#                   |
#              Fetch/Store Data
#                   |
#                   v
#                DATABASE


# CLIENT
# ------

# The client is usually the user's browser/device.

# Examples:
# - Chrome
# - Firefox
# - Safari

# The client:
# - Displays the frontend
# - Accepts user input
# - Sends requests to servers
# - Receives and displays responses


# SERVER
# ------

# A server is a computer/system that runs backend software
# and responds to requests from clients.

# It is typically available continuously over a network.

# The server:
# - Receives client requests
# - Runs application/business logic
# - Communicates with databases
# - Returns responses to clients


# DATABASE
# --------

# A database stores organized application data.

# Examples of data:
# - User accounts
# - Password hashes
# - Spotify playlists
# - Event tickets
# - Products
# - Orders

# Think of it as a highly structured system for storing,
# searching, updating, and retrieving data.


# ============================================================
# 7. BASIC REQUEST-RESPONSE CYCLE
# ============================================================

# Example: User visits a website.

# User enters:
# google.com
#
#       |
#       v
#
# Browser / Client
#
#       |
#       | HTTP Request
#       v
#
#     Internet
#
#       |
#       v
#
#     Server
#
#       |
#       | HTTP Response
#       v
#
# Browser receives website resources
#
#       |
#       v
#
# Browser renders the webpage


# The server may send resources such as:
# - HTML
# - CSS
# - JavaScript
# - Images
# - Data


# ============================================================
# 8. WHEN A DATABASE IS INVOLVED
# ============================================================

# Example:
# A user wants to view their Eventbrite tickets.

# CLIENT
# "Show me my tickets"
#
#       |
#       | Request
#       v
#
# SERVER
# "I need this user's ticket data"
#
#       |
#       | Query
#       v
#
# DATABASE
# Finds the user's tickets
#
#       |
#       | Returns data
#       v
#
# SERVER
# Processes the data and creates/prepares the response
#
#       |
#       v
#
# CLIENT
# Displays the tickets


# IMPORTANT:
# The client normally does NOT directly access the database.

# Instead:

# Client <----> Server <----> Database


# ============================================================
# 9. RESTAURANT ANALOGY
# ============================================================

# A web application can be compared to a restaurant.


# RESTAURANT              WEB APPLICATION
# ------------------------------------------------
# Customer/Table       -> Client / Frontend
# Kitchen/Chef         -> Server / Backend
# Larder/Ingredients  -> Database


# Imagine ordering food:

# CUSTOMER
# "I want pasta."
#
#       |
#       v
#
# KITCHEN
# Receives the order
#
#       |
#       v
#
# LARDER
# Provides ingredients
#
#       |
#       v
#
# KITCHEN
# Prepares the dish
#
#       |
#       v
#
# CUSTOMER
# Receives the finished dish


# In web development:

# CLIENT
# Requests information
#
#       |
#       v
#
# SERVER
# Processes the request
#
#       |
#       v
#
# DATABASE
# Provides required data
#
#       |
#       v
#
# SERVER
# Processes/prepares response
#
#       |
#       v
#
# CLIENT
# Displays the result


# ============================================================
# 10. SPOTIFY EXAMPLE
# ============================================================

# You log into Spotify and request your playlists.

# 1. Browser/client sends a request.
#
# 2. Server receives the request.
#
# 3. Server identifies what data is required.
#
# 4. Server retrieves relevant playlist data from the database.
#
# 5. Server processes the data and sends a response.
#
# 6. The frontend uses the response to display your playlists.


# ============================================================
# CORE IDEA TO REMEMBER
# ============================================================

# FRONTEND
# = What the user sees and interacts with.

# BACKEND
# = The logic and processing happening behind the scenes.

# DATABASE
# = Where persistent application data is stored.

# CLIENT
# = Requests something.

# SERVER
# = Processes the request.

# DATABASE
# = Stores/retrieves required data.

# SERVER
# = Sends a response.

# CLIENT
# = Displays the result.


# Simplified flow:

# USER
#   |
#   v
# CLIENT / FRONTEND
#   |
#   | REQUEST
#   v
# SERVER / BACKEND
#   |
#   | QUERY
#   v
# DATABASE
#   |
#   | DATA
#   v
# SERVER / BACKEND
#   |
#   | RESPONSE
#   v
# CLIENT / FRONTEND
#   |
#   v
# USER SEES THE RESULT


# ============================================================
# ONE-LINE SUMMARY
# ============================================================

# A modern web application typically consists of a frontend
# that users interact with, a backend that processes requests
# and runs application logic, and often a database that stores
# persistent data. Flask is a lightweight Python framework
# that can be used to build the backend/server side of a web
# application.