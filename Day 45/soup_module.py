from bs4 import BeautifulSoup

with open("Day 45\\beautiful.html") as file:
    content = file.read()
    # print(content)
soup = BeautifulSoup(content, "html.parser")
print(soup.title)
print(soup.prettify())
print(soup.title.name)

# <!--
# ====================================================
# BEAUTIFUL SOUP (BS4) - QUICK REVISION NOTES
# ====================================================

# 📌 What is Beautiful Soup?
# --------------------------------------------
# • A Python library for parsing HTML & XML.
# • Used for Web Scraping.
# • Converts HTML into a Python object.
# • Makes extracting website data easy.

# Think of it like:

# Website (HTML)
#        ↓
# BeautifulSoup
#        ↓
# Python Object
#        ↓
# Extract Data

# ====================================================
# 1. Installation
# ====================================================

# pip install beautifulsoup4

# (Optional)

# pip install lxml

# ====================================================
# 2. Import
# ====================================================

# from bs4 import BeautifulSoup

# (Optional parser)

# import lxml

# ====================================================
# 3. Read HTML File
# ====================================================

# Use Python's open().

# Example:

# with open("website.html") as file:
#     contents = file.read()

# contents is now a string containing the HTML.

# ====================================================
# 4. Create Soup Object
# ====================================================

# soup = BeautifulSoup(contents, "html.parser")

# Syntax:

# BeautifulSoup(markup, parser)

# Arguments:

# markup → HTML/XML string
# parser → html.parser / lxml

# ====================================================
# 5. Parsers
# ====================================================

# html.parser
# ✔ Built into Python
# ✔ Most commonly used

# lxml
# ✔ Faster
# ✔ Better for complex websites
# ✔ Install separately

# ====================================================
# 6. Access HTML Elements
# ====================================================

# Get title tag

# soup.title

# Output:

# <title>Angela's Personal Site</title>

# --------------------------------------------

# Get tag name

# soup.title.name

# Output:

# title

# --------------------------------------------

# Get text inside tag

# soup.title.string

# Output:

# Angela's Personal Site

# ====================================================
# 7. Access Other Tags
# ====================================================

# First paragraph

# soup.p

# First heading

# soup.h1

# First anchor

# soup.a

# First list item

# soup.li

# BeautifulSoup returns the FIRST matching tag.

# ====================================================
# 8. Print Entire HTML
# ====================================================

# print(soup)

# Prints entire HTML document.

# ====================================================
# 9. Prettify HTML
# ====================================================

# print(soup.prettify())

# Benefits:

# ✔ Proper indentation
# ✔ Easier debugging
# ✔ More readable HTML

# ====================================================
# 10. BeautifulSoup Workflow
# ====================================================

# Open HTML
#       ↓
# Read HTML
#       ↓
# Create Soup
#       ↓
# Parse HTML
#       ↓
# Search Tags
#       ↓
# Extract Data

# ====================================================
# 11. Important Concepts
# ====================================================

# Markup

# HTML & XML are markup languages.

# BeautifulSoup parses markup into Python objects.

# Parser

# Interprets the structure of HTML/XML.

# Tag

# Example:

# <h1>Hello</h1>

# Tag Name = h1

# Tag Text = Hello

# ====================================================
# 12. Common Mistakes
# ====================================================

# ❌ Forgetting file.read()

# ❌ Forgetting parser

# BeautifulSoup(contents)

# Should be

# BeautifulSoup(contents, "html.parser")

# ❌ Using .string on empty tags

# ❌ Forgetting to install bs4

# ====================================================
# 13. Code Example
# ====================================================

# from bs4 import BeautifulSoup

# # Read HTML file
# with open("website.html") as file:
#     contents = file.read()

# # Create BeautifulSoup object
# soup = BeautifulSoup(contents, "html.parser")

# # Entire title tag
# print(soup.title)

# # Tag name
# print(soup.title.name)

# # Text inside title
# print(soup.title.string)

# # First paragraph
# print(soup.p)

# # First anchor tag
# print(soup.a)

# # Pretty HTML
# print(soup.prettify())

# ====================================================
# 14. Output Example
# ====================================================

# <title>Angela's Personal Site</title>

# title

# Angela's Personal Site

# <p>I am a Python Developer.</p>

# <a href="https://www.google.com">Google</a>

# ====================================================
# 15. Quick Revision
# ====================================================

# BeautifulSoup
# ↓
# Parses HTML/XML

# BeautifulSoup(markup, parser)

# Common Parser
# ↓
# html.parser

# Read File
# ↓
# open() → read()

# Useful Methods

# .title
# .p
# .a
# .li
# .name
# .string
# .prettify()

# ====================================================
# ⭐ Golden Nuggets
# ====================================================

# ✔ BeautifulSoup converts HTML into Python objects.

# ✔ HTML is passed as a string (markup).

# ✔ html.parser is the default parser.

# ✔ lxml is a faster alternative parser.

# ✔ .title returns the whole tag.

# ✔ .name returns the tag name.

# ✔ .string returns the text inside the tag.

# ✔ .prettify() formats HTML for readability.

# ✔ BeautifulSoup usually returns the FIRST matching tag
#    unless you explicitly search for multiple tags
#    (covered in the next lesson).

# ====================================================
# 🧠 Memory Trick
# ====================================================

# Read
#   ↓
# Soup
#   ↓
# Parse
#   ↓
# Search
#   ↓
# Extract

# (RSPSE)

# Remember:
# "Read → Soup → Parse → Search → Extract"

# ====================================================
# -->