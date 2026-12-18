import os
import smtplib # this is the module that we are using to send emails

# connection = smtplib.SMTP("smtp.gmail.com", 587) # we are creating an instance of the SMTP class
# connection.starttls() # this is used to secure the connection
# connection.login(user=os.environ["SMTP_EMAIL"], password=os.environ["SMTP_APP_PASSWORD"])
# connection.sendmail(from_addr=os.environ["SMTP_EMAIL"], to_addrs=os.environ["SMTP_RECIPIENT"], msg="Subject:This is the subject\n\nThis is the body of my email")
# connection.close() # this is used to close the connection


    
with smtplib.SMTP("smtp.gmail.com", 587) as connection: # we are creating an instance of the SMTP class
    connection.starttls() # this is used to secure the connection
    connection.login(user=os.environ["SMTP_EMAIL"], password=os.environ["SMTP_APP_PASSWORD"])
    connection.sendmail(from_addr=os.environ["SMTP_EMAIL"], to_addrs=os.environ["SMTP_RECIPIENT"], msg="Subject:This is the subject\n\nThis is the body of my email")
 
# we can use the with statement to close the connection automatically
#with works like a try except finally block where finally is used to close the connection. with ensures that something is properly opened and automatically closed, even if an error occurs.