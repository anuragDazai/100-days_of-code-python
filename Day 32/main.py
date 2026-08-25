import smtplib # this is the module that we are using to send emails

# connection = smtplib.SMTP("smtp.gmail.com", 587) # we are creating an instance of the SMTP class
# connection.starttls() # this is used to secure the connection
# connection.login(user="tpurpous@gmail.com", password="hchc yotn hvoa vpfx") # this is used to login to the email account
# connection.sendmail(from_addr="tpurpous@gmail.com", to_addrs="dangerbhii@gmail.com", msg="Subject:This is the subject\n\nThis is the body of my email") # this is used to send the email, \n is used to create a new line and the subject: is used to create the subject of the email and after everything written in the msg parameter is the body of the email after /n
# connection.close() # this is used to close the connection




    
with smtplib.SMTP("smtp.gmail.com", 587) as connection: # we are creating an instance of the SMTP class
    connection.starttls() # this is used to secure the connection
    connection.login(user="tpurpous@gmail.com", password="hchc yotn hvoa vpfx") # this is used to login to the email account
    connection.sendmail(from_addr="tpurpous@gmail.com", to_addrs="dangerbhii@gmail.com", msg="Subject:This is the subject\n\nThis is the body of my email") # this is used to send the email, \n is used to create a new line and the subject: is used to create the subject of the email and after everything written in the msg parameter is the body of the email after /n
 
# we can use the with statement to close the connection automatically
#with works like a try except finally block where finally is used to close the connection. with ensures that something is properly opened and automatically closed, even if an error occurs.