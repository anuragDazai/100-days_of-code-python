import smtplib
from scrape import Scraper


class sendText:
    def __init__(self, message):
        self.sender = "tpurpous@gmail.com"
        self.sender_pw = "hchc yotn hvoa vpfx"
        self.reciever = "dangerbhii@gmail.com"
        self.price = int(message[0])
        self.url = message[1]

    def send_email(self):
        if self.price < 1000000:
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(user=self.sender, password=self.sender_pw)
                connection.sendmail(from_addr=self.sender, to_addrs=self.reciever, msg=f'Subject: Amazon Price Alert\n\nProduct link: {self.url}\nPrice: {self.price:.2f} Rs') 


product = Scraper()
send_text = sendText(product.scrape())
send_text.send_email()