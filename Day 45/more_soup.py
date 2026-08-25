from bs4 import BeautifulSoup

with open("Day 45\\beautiful.html") as file:
    content = file.read()
    # print(content)

soup = BeautifulSoup(content, "html.parser")
all_anchor_tags = soup.find_all(name="a") # this will return a list of all anchor tags in the html file
print(all_anchor_tags)

for tag in all_anchor_tags:
    print(tag.getText()) # this will return the text inside the anchor tag
    print(tag.get("href")) # this will return the href attribute of the anchor tag

heading = soup.find(name="h1", id="name") # this will return the first h1 tag with id name
print(heading.text) # this will return the text inside the h1 tag

name = soup.seclect_one(selector="#name") # this will return the first element with id name
print(name) # this will return the first element with id name


# ====================================================
# BEAUTIFUL SOUP - FINDING & SELECTING ELEMENTS
# ====================================================

# 📌 Goal
# --------------------------------------------
# Find and extract specific HTML elements,
# their text, attributes, IDs, classes,
# or use CSS selectors for precise selection.

# ====================================================
# 1. find_all()
# ====================================================

# Returns ALL matching elements as a list.

# Syntax:

# soup.find_all("tag")

# Example:

# links = soup.find_all("a")

# Returns:

# [
#     <a>Google</a>,
#     <a>Facebook</a>,
#     <a>Amazon</a>
# ]

# Common tags:

# "a"
# "p"
# "h1"
# "div"
# "li"

# ====================================================
# 2. find()
# ====================================================

# Returns ONLY the FIRST matching element.

# Syntax:

# soup.find("tag")

# Useful when only one element is needed.

# ====================================================
# 3. Get Text
# ====================================================

# Extract only the visible text.

# tag.getText()

# or

# tag.text

# Example:

# for tag in soup.find_all("a"):
#     print(tag.getText())

# Output:

# Google
# Facebook
# Amazon

# ====================================================
# 4. Get Attributes
# ====================================================

# Use .get()

# Syntax:

# tag.get("attribute")

# Example:

# tag.get("href")

# Output:

# https://google.com

# Common Attributes

# href
# src
# id
# class
# title

# ====================================================
# 5. Find by ID
# ====================================================

# Syntax:

# soup.find(name="h1", id="name")

# Returns

# <h1 id="name">Angela</h1>

# Useful when IDs are unique.

# ====================================================
# 6. Find by Class
# ====================================================

# Python keyword "class" is reserved.

# Use:

# class_

# Syntax:

# soup.find(
#     name="h3",
#     class_="heading"
# )

# ====================================================
# 7. Useful Tag Properties
# ====================================================

# .name
# → Tag name

# .string
# → Text inside tag

# .getText()
# → Visible text

# .get()
# → Attribute value

# ====================================================
# 8. CSS Selectors
# ====================================================

# BeautifulSoup supports CSS selectors!

# ------------------------------------
# select_one()
# ------------------------------------

# Returns FIRST match

# Example:

# soup.select_one("p a")

# Meaning:

# Find an <a>
# inside a <p>

# ------------------------------------
# select()
# ------------------------------------

# Returns ALL matches

# Example:

# soup.select("a")

# Returns all links.

# ====================================================
# 9. CSS Selector Examples
# ====================================================

# Tag

# "a"

# ID

# "#name"

# Class

# ".heading"

# Nested

# "div p a"

# Meaning:

# a inside p
# inside div

# ====================================================
# 10. Workflow
# ====================================================

# Read HTML
#       ↓
# Create Soup
#       ↓
# Find Element
#       ↓
# Extract
#       ↓
# Use Data

# ====================================================
# 11. Complete Example
# ====================================================

# from bs4 import BeautifulSoup

# with open("website.html") as file:
#     contents = file.read()

# soup = BeautifulSoup(contents, "html.parser")

# # Find all links
# links = soup.find_all("a")

# for link in links:
#     print(link.getText())
#     print(link.get("href"))

# # Find by ID
# heading = soup.find(name="h1", id="name")
# print(heading.getText())

# # Find by class
# section = soup.find(
#     name="h3",
#     class_="heading"
# )
# print(section.getText())

# # CSS Selector
# company = soup.select_one("p a")
# print(company.get("href"))

# # All headings
# all_headings = soup.select(".heading")
# print(all_headings)

# ====================================================
# 12. CSS Selector Cheat Sheet
# ====================================================

# Selector        Meaning

# "a"             All <a>

# "p"             All <p>

# "h1"            All <h1>

# "#name"         id="name"

# ".heading"      class="heading"

# "div p"         p inside div

# "div a"         a inside div

# "p a"           a inside p

# ====================================================
# 13. Common Mistakes
# ====================================================

# ❌ Using class instead of class_

# Wrong

# class="heading"

# Correct

# class_="heading"

# ------------------------

# ❌ Using find() expecting multiple items

# Use

# find_all()

# ------------------------

# ❌ Forgetting get()

# Wrong

# tag.href

# Correct

# tag.get("href")

# ------------------------

# ❌ Forgetting CSS selector symbols

# ID

# #id

# Class

# .class

# ====================================================
# 14. When to Use What?
# ====================================================

# Need first item?
# → find()

# Need all items?
# → find_all()

# Need complex selection?
# → select()

# Need first CSS match?
# → select_one()

# Need text?
# → getText()

# Need attribute?
# → get()

# ====================================================
# 🧠 Memory Trick
# ====================================================

# find()
# ↓

# ONE

# find_all()
# ↓

# MANY

# select_one()
# ↓

# ONE (CSS)

# select()
# ↓

# MANY (CSS)

# .getText()
# ↓

# TEXT

# .get()
# ↓

# ATTRIBUTE

# ====================================================
# ⭐ Golden Nuggets
# ====================================================

# ✔ find() → First match.

# ✔ find_all() → All matches (list).

# ✔ select_one() → First CSS selector match.

# ✔ select() → All CSS selector matches.

# ✔ .getText() extracts visible text.

# ✔ .get("href") extracts attribute values.

# ✔ class_ is used instead of class.

# ✔ CSS selectors are the most powerful way
# to navigate complex HTML structures.

# ✔ Think of BeautifulSoup as drilling through
# the HTML tree until you reach the exact
# element you need.

# ====================================================
