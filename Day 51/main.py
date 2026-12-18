from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver.common.keys import Keys
import os

# Initial login cred and URL
EMAIL = os.environ["Y_ACCOUNT_EMAIL"]
PASSWORD = os.environ["Y_ACCOUNT_PASSWORD"]
URL = "https://app.100daysofpython.dev/services/y"
PROMISED_DOWN = 150
PROMISED_UP = 10


class InternetSpeedTwitterBot:
    def __init__(self):
        # Initialize the Selenium driver
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()   
        
        # Initialize the down and up speed properties
        self.down = 0
        self.up = 0

    def get_internet_speed(self):
        print("Navigating to speedtest.net...")
        self.driver.get("https://www.speedtest.net/")
        
        # Give the page a moment to load
        time.sleep(3)
        
        print("Starting the speed test...")
        # Target the main "Go" button
        go_button = self.driver.find_element(By.XPATH, '//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[2]/button/h1')
        go_button.click()
        
        print("Waiting 60 seconds for the test to complete...")
        time.sleep(60)
        
        self.down = self.driver.find_element(By.XPATH, '//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[2]/div[2]/div[1]/div[1]/div/h3').text
        self.up = self.driver.find_element(By.XPATH, '//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[2]/div[2]/div[1]/div[2]/div/h3').text
        
        print(f"Down: {self.down} Mbps")
        print(f"Up: {self.up} Mbps")

    def tweet_at_provider(self):
        print("Navigating to Y...")
        self.driver.get(URL)
        wait = WebDriverWait(self.driver, 15)

        # 1. Login sequence using the Y-specific logic
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.y-login-link'))).click()

        email = wait.until(EC.element_to_be_clickable((By.NAME, 'email')))
        email.click()
        email.clear()
        email.send_keys(EMAIL)
        
        password = wait.until(EC.element_to_be_clickable((By.NAME, 'password')))
        password.click()
        password.clear()
        password.send_keys(PASSWORD)
        password.send_keys(Keys.ENTER) # Added to submit the login form

        print("Logged in! Preparing to post...")
        
        # 2. Compose the Post
        post_compose = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="tweet-compose"]')))
        
        post_text = f"Hey Internet Provider, why is my internet speed {self.down}down/{self.up}up when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?"
        post_compose.send_keys(post_text)
        
        # 3. Send the Post
        post_button = wait.until(EC.element_to_be_clickable((By.ID, 'post-btn')))
        post_button.click()
        
        print("Post sent successfully!")

# Initialize the object
bot = InternetSpeedTwitterBot()

# Execute the workflow
bot.get_internet_speed()
bot.tweet_at_provider()