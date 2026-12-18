from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
import time
import os

USERNAME = os.environ["INSTAGRAM_USERNAME"]
PASSWORD = os.environ["INSTAGRAM_PASSWORD"]
BASE_URL = "https://app.100daysofpython.dev/services/share-a-naan"   
LOGIN_URL = f"{BASE_URL}/login"
SIMILAR_ACCOUNT = "chefsteps"

class InstaFollower:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()

    def login(self):
        print(f"Navigating to: {LOGIN_URL}")
        self.driver.get(LOGIN_URL)
        wait = WebDriverWait(self.driver, 10)
        
        username_field = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        username_field.clear()
        username_field.send_keys(USERNAME)
        
        password_field = self.driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(PASSWORD)
        password_field.send_keys(Keys.ENTER)
        
        print("Credentials submitted. Handling potential post-login modals...")
        
        # 1. Target the 'Not now' button specifically inside the save login modal container
        try:
            save_info_btn = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//*[@id='popup-save-login']//*[contains(text(), 'Not now')]"))
            )
            save_info_btn.click()
            print("Handled login info prompt.")
        except Exception as e:
            print(f"Could not dismiss save info prompt: {e}")

        # 2. Target the 'Not now' button specifically inside the notification modal container
        try:
            notifications_btn = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//*[@id='popup-notifications']//*[contains(text(), 'Not Now')]"))
            )
            notifications_btn.click()
            print("Handled notifications prompt.")
        except Exception as e:
            print(f"Could not dismiss notifications prompt: {e}")

    def find_followers(self):
        target_profile_url = f"{BASE_URL}/u/{SIMILAR_ACCOUNT}"
        print(f"Navigating to target profile: {target_profile_url}")
        self.driver.get(target_profile_url)
        wait = WebDriverWait(self.driver, 10)
        
        followers_trigger = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'followers')]"))
        )
        followers_trigger.click()
        print("Followers modal window opened.")
        
        modal_scrollbar = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "div.followers-scroll"))
        )
        
        print("Beginning layout list scroll...")
        for i in range(10):
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight", 
                modal_scrollbar
            )
            print(f"Scrolled window frame dynamic block: {i + 1}")
            time.sleep(2)

    def follow(self):
        print("Waiting for follow buttons to load in the viewport...")
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.followers-scroll button.naan-follow-btn")))

        print("Gathering available follow buttons inside the list container...")
        follow_buttons = self.driver.find_elements(By.CSS_SELECTOR, "div.followers-scroll button.naan-follow-btn")
        
        print(f"Found {len(follow_buttons)} candidates to evaluate.")
        
        for button in follow_buttons:
            # Check the data attribute directly instead of reading dynamic inner text string
            if button.get_attribute("data-following") == "false":
                try:
                    button.click()
                    print("Successfully sent follow request action call.")
                    time.sleep(1) 
                    
                except ElementClickInterceptedException:
                    print("Click intercepted! Detected an 'Unfollow confirmation' pop-up screen.")
                    try:
                        cancel_button = self.driver.find_element(By.XPATH, "//*[contains(text(), 'Cancel')]")
                        cancel_button.click()
                        print("Dismissed confirmation popup successfully. Continuing run loop workflow...")
                        time.sleep(1)
                    except Exception as inner_error:
                        print(f"Failed to clear modal container: {inner_error}")
                        continue

bot = InstaFollower()
bot.login()
bot.find_followers()
bot.follow()