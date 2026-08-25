# Import the required libraries
import pandas as pd  # Used for reading the text file and handling data
import datetime as dt  # Used to check the current day of the week
import smtplib  # Used to establish a connection with the SMTP email server

# Define the recipient's email address
EMAIL = "dangerbhii@gmail.com"


class getQuote: 
    """
    A class used to retrieve a random motivational quote from a specified text file.
    """ 
    def __init__(self):
        # Read the 'quotes.txt' file using pandas. 
        # header=None means there are no column names in the file.
        # sep=r'\n' ensures that each line in the text file is treated as a separate row.
        # engine='python' is used to avoid issues with standard C parser for newline-separated files.
        self.quote = pd.read_csv(r"Day 32\quotes.txt", header=None, sep=r'\n', engine='python')
        
        # Randomly sample exactly one quote (row) from the dataframe.
        # .iloc[0, 0] extracts the string value from the sampled row and column 0.
        self.quote_list = self.quote.sample(n=1).iloc[0, 0]

    def get_quote(self):
        """Returns the randomly selected motivational quote."""
        return self.quote_list

class sendQuote:
    """
    A class used to send the generated quote via email.
    """
    def __init__(self, message, head):
        # Define the sender's email credentials and recipient's address
        self.from_email = "tpurpous@gmail.com"
        self.to_email = EMAIL
        
        # App password used for authenticating with Gmail's SMTP server securely.
        # WARNING: Usually, it's safer to store this in environment variables (.env).
        self.password = "hchc yotn hvoa vpfx"
        
        # Store the email subject and body content
        self.message = message 
        self.head = head
    
    def send_quote(self):
        """
        Sends the assigned quote via email, provided the current day is Saturday.
        """
        # Retrieve the current day of the week as an integer.
        # Monday is 0 and Sunday is 6, so Saturday is 5.
        day = dt.datetime.now().weekday()
        
        # Check if today is Saturday (index 5)
        if day == 5:
            try:
                # Establish a secure SMTP connection to Gmail's server on port 587
                with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                    # Upgrade the connection to a secure TLS encrypted connection
                    connection.starttls() 
                    
                    # Log in to the email account using the provided credentials
                    connection.login(user=self.from_email, password=self.password) 
                    
                    # Send the email with the given subject and message body
                    connection.sendmail(
                        from_addr=self.from_email,
                        to_addrs=self.to_email,
                        msg=f"Subject: {self.head}\n\n{self.message}"
                    )
            except Exception as e:
                # Catch any exceptions (like network issues, auth errors) and print them
                print(f"An error occurred: {e}")
            finally:
                # This block runs whether an exception occurred or not
                print("Email sending process finished!")
        else:
            # If the current day is not Saturday, simply print a message
            print("Not Saturday, email not sent.")

# 1. Instantiate the getQuote class and fetch a random quote
quote = getQuote().get_quote()

# 2. Print the selected quote to the console for verification
print(f"Selected Quote: {quote}")

# 3. Instantiate the sendQuote class with the quote and subject, then trigger the email sending process
sendQuote(quote, "Motivational Quote").send_quote()