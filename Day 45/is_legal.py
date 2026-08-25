# ============================================================
# WEB SCRAPING - LAW & ETHICS
# ============================================================

# ============================================================
# 1. WHY THIS TOPIC MATTERS
# ============================================================

# Web scraping allows us to collect data from websites automatically.
#
# Just because we CAN scrape a website
# DOES NOT mean we SHOULD.
#
# Before scraping always think:
#
# 1. Is it legal?
# 2. Is it ethical?
# 3. Am I respecting the website owner?


# ============================================================
# 2. IS WEB SCRAPING LEGAL?
# ============================================================

# There is NO universal answer.
#
# It depends on:
#
# - What data is being scraped
# - Whether it is copyrighted
# - Whether login/authentication is required
# - Whether the data is being used commercially
#
# Publicly available data is generally treated differently
# from copyrighted or private data.


# ============================================================
# 3. IMPORTANT LAWSUITS
# ============================================================

# Case 1
#
# Genius vs Google
#
# Genius claimed Google scraped song lyrics and displayed
# them directly in search results.
#
# Reason:
#
# Users no longer needed to visit Genius,
# reducing their traffic and advertising revenue.
#
# Result:
#
# Genius lost the lawsuit.


# ------------------------------------------------------------

# Case 2
#
# hiQ vs LinkedIn
#
# hiQ scraped publicly available LinkedIn profile data
# for commercial purposes.
#
# LinkedIn sued hiQ.
#
# Result:
#
# LinkedIn lost.
#
# This suggested that scraping publicly available data
# is not automatically illegal.


# ============================================================
# 4. PUBLIC DATA vs PRIVATE DATA
# ============================================================

# Generally safer:
#
# ✓ Public webpages
# ✓ No login required
# ✓ Public information
#
#
# Risky / Illegal:
#
# ✗ Password protected pages
# ✗ Private user information
# ✗ Data behind authentication


# ============================================================
# 5. COPYRIGHT
# ============================================================

# Even if data is public,
# copyright still exists.
#
# Examples:
#
# YouTube videos
#
# Spotify music
#
# Medium articles
#
# Images
#
# Books
#
# Movies
#
# You CANNOT scrape these and
# commercially reuse them.


# ============================================================
# 6. LOGIN PROTECTED DATA
# ============================================================

# If you need to log in:
#
# Facebook
#
# Instagram
#
# Twitter
#
# LinkedIn
#
# etc...
#
# Then you have agreed to the website's Terms of Service.
#
# Scraping this data may violate those terms.


# ============================================================
# 7. COMMERCIAL vs PERSONAL USE
# ============================================================

# Personal Project
#
# Low risk.
#
#
# Commercial Business
#
# Much higher legal risk.
#
# Especially if your business depends
# on another company's data.


# ============================================================
# 8. JUST BECAUSE IT'S LEGAL...
# ============================================================

# Doesn't mean websites will allow it.
#
# Websites may use:
#
# CAPTCHA
#
# reCAPTCHA
#
# Bot detection
#
# Rate limiting
#
# IP blocking
#
# Cloudflare
#
# These are designed to stop automated scraping.


# ============================================================
# 9. ETHICS
# ============================================================

# Ethics asks:
#
# "Is this the right thing to do?"
#
# Even if something is technically legal,
# it may still be unfair to the website owner.
#
# Good Rule:
#
# Treat other websites the way
# you would want your own website treated.


# ============================================================
# 10. ALWAYS USE AN API IF AVAILABLE
# ============================================================

# Preferred order:
#
# API
# ↓
# Web Scraping
#
# APIs are built specifically for developers.
#
# They are:
#
# Faster
#
# More reliable
#
# More stable
#
# Officially supported


# ============================================================
# 11. RESPECT THE WEBSITE OWNER
# ============================================================

# Never spam requests.
#
# Why?
#
# Every request consumes server resources.
#
# Too many requests can:
#
# Slow the website
#
# Affect real users
#
# Potentially resemble a DDoS attack.


# ============================================================
# 12. robots.txt
# ============================================================

# Before scraping:
#
# Visit:
#
# website.com/robots.txt
#
#
# Example:
#
# https://news.ycombinator.com/robots.txt
#
#
# robots.txt tells bots:
#
# What is allowed
#
# What is disallowed
#
# Crawl delay recommendations


# ============================================================
# 13. User-agent
# ============================================================

# User-agent identifies the crawler.
#
# robots.txt can specify:
#
# User-agent: *
#
# Meaning:
#
# These rules apply to every bot.


# ============================================================
# 14. Disallow
# ============================================================

# Example:
#
# Disallow: /reply
#
# Means:
#
# Do NOT scrape this endpoint.
#
# These pages usually involve
# actions intended for humans.


# ============================================================
# 15. Crawl-delay
# ============================================================

# Some websites specify:
#
# Crawl-delay: 30
#
# Meaning:
#
# Wait 30 seconds
# before making another request.
#
# Respect this.


# ============================================================
# 16. Good Scraping Habits
# ============================================================

# ✓ Use APIs whenever possible.
#
# ✓ Check robots.txt.
#
# ✓ Read Terms of Service.
#
# ✓ Add delays between requests.
#
# ✓ Respect website resources.
#
# ✓ Don't overload servers.
#
# ✓ Don't scrape copyrighted material.
#
# ✓ Don't scrape login-protected pages.
#
# ✓ Think before commercializing scraped data.


# ============================================================
# 17. BAD PRACTICES
# ============================================================

# ✗ Infinite scraping loops.
#
# ✗ Thousands of requests per second.
#
# ✗ Ignoring robots.txt.
#
# ✗ Ignoring crawl-delay.
#
# ✗ Copying copyrighted content.
#
# ✗ Selling scraped copyrighted data.
#
# ✗ Scraping authenticated pages.
#
# ✗ Building businesses on data
#   without understanding legal risks.


# ============================================================
# 18. GOLDEN RULES
# ============================================================

# Rule 1
#
# Public ≠ Free to commercialize.
#
#
# Rule 2
#
# Copyright still applies.
#
#
# Rule 3
#
# Prefer APIs over scraping.
#
#
# Rule 4
#
# Respect robots.txt.
#
#
# Rule 5
#
# Don't overload servers.
#
#
# Rule 6
#
# Think ethically, not just legally.
#
#
# Rule 7
#
# If your business depends on another
# company's data, understand the legal risks.
#
# ============================================================