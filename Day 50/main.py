from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException


# Initial login cred and URL
EMAIL = "Dazai@test.com"
PASSWORD = "dazai@1234"
URL = "https://app.100daysofpython.dev/services/tindog/u/WciteFhMmi8m0RDhpqT4B8H0mSCdtYAH"


# Chrome options and chrome appilcation initilization
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

# Initilisating a new chrome window and open the URL
driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get(URL)

# creating or login account
def login():
    # initial login setup
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.btn-tindog-login'))).click()
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.btn-facebark'))).click()

    # window swtich from one window to another window.
    fb_login_window = driver.window_handles[1]
    driver.switch_to.window(fb_login_window)
    print(driver.title)


    email = wait.until(EC.element_to_be_clickable((By.NAME, 'email')))
    email.click()
    email.clear()
    email.send_keys(EMAIL)
    password = wait.until(EC.element_to_be_clickable((By.NAME, 'pass')))
    password.click()
    password.clear()
    password.send_keys(PASSWORD)
    login_btn = driver.find_element(By.TAG_NAME, "button")
    login_btn.click()


    tindog = driver.window_handles[0]
    driver.switch_to.window(tindog)

    allow = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'btn-primary')))
    allow.click()
    time.sleep(1)
    allow = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'btn-primary')))
    allow.click()
    time.sleep(1)
    allow = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'btn-primary')))
    allow.click()
    time.sleep(1)

def auto_swipe():
    # Wait a few seconds for the main dashboard and profiles to fully load after logging in
    time.sleep(5)
    
    # Set the number of profiles you want to swipe on
    for n in range(100):
        # 1-second delay between swipes to avoid getting rate-limited or blocked by the server
        time.sleep(1)
        
        try:
            print(f"Attempting swipe {n+1}...")
            # Note: You may need to update the CSS_SELECTOR based on the exact TinDog/Tinder button class
            # Common 100 Days of Code targets use XPath or specific button classes. 
            like_button = driver.find_element(By.CSS_SELECTOR, '.btn-like') 
            like_button.click()
            
        # If the click is blocked, it usually means a "Match" pop-up appeared
        except ElementClickInterceptedException:
            try:
                print("Click intercepted! Checking for a match pop-up...")
                # Update this selector to match the "Continue Swiping" or "Close" button on the match screen
                match_popup = driver.find_element(By.CSS_SELECTOR, ".match-popup-link")
                match_popup.click()
                print("Pop-up closed. Resuming swipes.")
            except NoSuchElementException:
                print("Could not find the close button. Waiting 2 seconds to let UI settle...")
                time.sleep(2)
        
        # Catch-all for when the app runs out of profiles or fails to load the next card
        except NoSuchElementException:
            print("Like button not found. You might be out of profiles!")
            break

# Execute the functions
login()
auto_swipe()
