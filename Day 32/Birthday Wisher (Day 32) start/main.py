###############################################################################
#                    BIRTHDAY WISHER - AUTOMATED EMAIL SYSTEM                 #
###############################################################################
# 
# PROJECT OVERVIEW:
# This application automates sending personalized birthday greeting emails to
# contacts on their special day. The workflow is:
#   1. Read a CSV file containing contact names, emails, and birthdates
#   2. Check if today's date matches any birthday in the database
#   3. Pick a random letter template and personalize it with the recipient's name
#   4. Send the personalized greeting via Gmail's SMTP server
#
# SETUP REQUIREMENTS:
#   - birthdays.csv file with columns: name, email, month, day, year
#   - letter_templates/ folder with template files (letter_1.txt, letter_2.txt, etc.)
#   - Each template should contain the placeholder [NAME] to be replaced dynamically
#   - Gmail account with "App Password" enabled (for security via 2FA)
#
# MODULES USED:
#   - datetime (dt): Used to get today's date and compare with birthdays
#   - smtplib: Enables connection to Gmail's SMTP server for sending emails
#   - random: Selects one random letter template from available options
#   - pandas (pd): Reads and filters the CSV data efficiently
#
###############################################################################

import datetime as dt
import smtplib
import random
import os
import pandas as pd


class Checker:
    """
    A class to manage birthday checking and automated email sending.
    
    This class handles:
    - Loading birthday data from a CSV file
    - Identifying people with birthdays matching today's date
    - Sending personalized birthday letters via email
    
    Attributes:
        data (DataFrame): Loaded CSV data containing contact information
        today (datetime): Current date and time
        bday_people (DataFrame): Filtered data of people with today's birthday
    """
    
    def __init__(self):
        """
        Initialize the Checker instance.
        
        This constructor:
        1. Reads the birthdays.csv file into a pandas DataFrame
        2. Gets today's current date and time
        3. Filters the DataFrame to find all people whose birthday is today
           - Matches by comparing month AND day (ignores year)
           - Uses boolean indexing for efficient filtering
        
        The filtered result is stored in self.bday_people for later processing.
        """
        # Read the CSV file containing all contacts and their birthday information
        # Expected columns: name, email, month, day, year
        self.data = pd.read_csv("Day 32\\Birthday Wisher (Day 32) start\\birthdays.csv")
        
        # Capture today's date and time for comparison with birthday dates
        self.today = dt.datetime.now()
        
        # Filter the DataFrame to find people with birthdays matching today
        # This uses two conditions with & (AND) operator:
        # - self.data["month"] == self.today.month: Month matches today's month
        # - self.data["day"] == self.today.day: Day matches today's day
        # The year is ignored (you don't resend emails yearly to keep inbox clean)
        self.bday_people = self.data[
            (self.data["month"] == self.today.month) &
            (self.data["day"] == self.today.day)
        ]

    def sendLetter(self):
        """
        Send personalized birthday letters to all people with today's birthday.
        
        This method:
        1. Iterates through each person who has a birthday today
        2. Reads a random letter template from the templates folder
        3. Replaces the placeholder [NAME] with the person's actual name
        4. Sends the personalized letter via email using send_email()
        
        The iteration uses iterrows() which provides both index and row data.
        Note: If no birthdays match today, this loop simply doesn't execute.
        """
        # Iterate through each row in bday_people (each person with a birthday today)
        # index: row number in the DataFrame (not directly used here)
        # row: a Series containing all column values for that person
        for index, row in self.bday_people.iterrows():
            # Extract the person's name from the "name" column
            name = row["name"]
            
            # Extract their email address from the "email" column
            email = row["email"]

            # Randomly select a letter template (assumes 1-3 template files exist)
            # random.randint(1, 3) returns 1, 2, or 3 randomly
            # The template files should be named: letter_1.txt, letter_2.txt, letter_3.txt
            letter_path = f"Day 32\\Birthday Wisher (Day 32) start\\letter_templates\\letter_{random.randint(1,3)}.txt"

            # Open and read the selected letter template file
            # Using 'with' ensures the file is properly closed after reading
            with open(letter_path) as letter_file:
                # Read the entire file contents into a string
                letter_content = letter_file.read()
                
                # Replace the placeholder [NAME] with the actual person's name
                # .replace() returns a new string (original is unchanged)
                personalized_letter = letter_content.replace("[NAME]", name)

            # Call the email sending method with the personalized letter and recipient email
            # This separates the email logic from the letter preparation logic
            self.send_email(personalized_letter, email)

    def send_email(self, personalized_letter, email):
        """
        Send a personalized letter via Gmail's SMTP server.
        
        This method:
        1. Establishes a secure TLS connection to Gmail's SMTP server (port 587)
        2. Authenticates using the sender's email and app password
        3. Sends the email with subject line and personalized message body
        
        Security Notes:
        - Your Gmail password should NEVER be hardcoded in production!
        - Use environment variables or a .env file to store sensitive credentials
        - Enable 2-Factor Authentication on your Gmail account
        - Generate an "App Password" specifically for this application
        
        Args:
            personalized_letter (str): The email body containing the personalized message
            email (str): The recipient's email address
        """
        # Sender's email address (the account sending the birthday greetings)
        from_email = os.environ["SMTP_EMAIL"]
        
        # App password for authentication with Gmail
        # ⚠️ SECURITY WARNING: This should be stored in an environment variable!
        # Never commit actual passwords to version control
        # To generate an App Password:
        #   1. Go to myaccount.google.com/security
        #   2. Enable 2-Step Verification (if not already enabled)
        #   3. Go to Security -> App Passwords
        #   4. Select Mail and Windows Computer
        #   5. Copy the generated 16-character password
        password = os.environ["SMTP_APP_PASSWORD"]

        # Establish a connection to Gmail's SMTP server
        # SMTP (Simple Mail Transfer Protocol) is the standard for sending emails
        # Port 587 is the standard for TLS connections (secure, encrypted)
        # 'with' statement ensures the connection is properly closed after use
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            # Upgrade the connection to a secure TLS (SSL/TLS) encrypted connection
            # This ensures the password and email content are encrypted in transit
            connection.starttls()
            
            # Log in to the Gmail account with the provided credentials
            # Both fields are required for successful authentication
            connection.login(user=from_email, password=password)
            
            # Send the email with all required information
            connection.sendmail(
                # The email address sending the message
                from_addr=from_email,
                # The recipient's email address
                to_addrs=email,
                # The complete email message in RFC 822 format
                # Subject line is followed by double newline, then the body
                msg=f"Subject:Happy Birthday!\n\n{personalized_letter}"
            )


###############################################################################
#                              MAIN EXECUTION                                 #
###############################################################################

# Create an instance of the Checker class
# This initializes the class by:
#   1. Loading the birthdays.csv file
#   2. Getting today's date
#   3. Filtering for people with birthdays today
bday_letter = Checker()

# Execute the sendLetter() method to process and send birthday emails
# If today matches any birthdays in the CSV:
#   - A random letter template is selected
#   - The [NAME] placeholder is replaced with the person's name
#   - The personalized email is sent to their address
# If no birthdays match today's date, the method simply does nothing
bday_letter.sendLetter()