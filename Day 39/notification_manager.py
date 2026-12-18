import os
import smtplib

class NotificationManager:
    def __init__(self, cheap_flights):
        self.cheap_flights = cheap_flights

    def send_notification(self):
        with smtplib.SMTP("smtp.gmail.com", 587) as connection: 
            connection.starttls() 
            sender = os.environ["SMTP_EMAIL"]
            connection.login(user=sender, password=os.environ["SMTP_APP_PASSWORD"])
            connection.sendmail(from_addr=sender, to_addrs=os.environ["SMTP_RECIPIENT"], msg=f"Subject:Flight Deal Alert!\n\nCheapest Flight Found:\n{self.cheap_flights}")