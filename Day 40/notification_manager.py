import smtplib

class NotificationManager:
    def __init__(self, cheap_flights):
        self.cheap_flights = cheap_flights

    def send_notification(self):
        with smtplib.SMTP("smtp.gmail.com", 587) as connection: 
            connection.starttls() 
            connection.login(user="tpurpous@gmail.com", password="hchc yotn hvoa vpfx")
            connection.sendmail(from_addr="tpurpous@gmail.com", to_addrs="dangerbhii@gmail.com", msg=f"Subject:Flight Deal Alert!\n\nCheapest Flight Found:\n{self.cheap_flights}")