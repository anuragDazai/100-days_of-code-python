from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import time
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from datetime import datetime, timedelta

URL = "https://appbrewery.github.io/gym/"
EMAIL = os.environ["GYM_EMAIL"]
PASSWORD = os.environ["GYM_PASSWORD"]

metrics = {
    "classes_booked": 0,
    "waitlists_joined": 0,
    "already_booked_or_waitlisted": 0
}

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
user_data_dir = os.path.join(os.getcwd(), "Day 49/Day_49_profile")
os.makedirs(user_data_dir, exist_ok=True)
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()
driver.get(URL)


def retry(func, retries=7, description=None, *args, **kwargs):
    for i in range(retries):
        print(f"Trying {description}. Attempt: {i + 1}/{retries}")
        try:
            return func(*args, **kwargs)
        except TimeoutException:
            if i == retries - 1:
                raise

def login(email, password):
    driver.get(URL)
    wait = WebDriverWait(driver, 10)
    
    try:
        if driver.find_elements(By.ID, "schedule-page"):
            print("[SUCCESS] Found persistent session. Already logged in!")
            return
    except Exception:
        pass 
        
    join_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[class*='Home_heroButton']")))
    join_button.click()
        
    email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
    email_input.clear()
    email_input.send_keys(email)
        
    password_input = driver.find_element(By.NAME, "password")
    password_input.clear()
    password_input.send_keys(password)
        
    driver.find_element(By.ID, "submit-button").click()

    wait.until(EC.visibility_of_element_located((By.ID, "schedule-page")))
    print("[SUCCESS] Logged into schedule interface.")

def execute_booking_action(button_id):
    wait = WebDriverWait(driver, 5)
    
    button = wait.until(EC.element_to_be_clickable((By.ID, button_id)))
    status_text = button.text.strip().lower()

    if status_text in ["booked", "waitlisted"]:
        print(f"[SKIP] Slot {button_id} is already taken/booked.")
        metrics["already_booked_or_waitlisted"] += 1
        return True

    if button.is_enabled():
        button.click()
        
        WebDriverWait(driver, 5).until(
            lambda d: d.find_element(By.ID, button_id).text.strip().lower() in ["booked", "waitlisted"]
        )
        
        final_text = driver.find_element(By.ID, button_id).text.strip().lower()
        if "waitlist" in final_text or "waiting" in final_text:
            print(f"[WAITLIST] Successfully joined waitlist for target: {button_id}")
            metrics["waitlists_joined"] += 1
        else:
            print(f"[SUCCESS] Target slot {button_id} successfully booked!")
            metrics["classes_booked"] += 1
            
        return True
    else:
        print(f"[DISABLED] Button {button_id} is disabled.")
        metrics["already_booked_or_waitlisted"] += 1
        return True
        
def process_targeted_booking(day, time_str):
    if "dashboard" not in driver.current_url and "gym" not in driver.current_url:
        driver.get(URL)
        
    normalized_time = None
    for fmt in ("%I%p", "%I %p", "%H:%M", "%I:%M %p", "%I:%M%p"):
        try:
            clean_time = time_str.strip().upper().replace(" ", "")
            normalized_time = datetime.strptime(clean_time, fmt).strftime("%H:%M")
            break
        except ValueError:
            continue
            
    if not normalized_time:
        raise ValueError(f"Could not parse time format: '{time_str}'.")

    weekdays = {
        "monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3,
        "friday": 4, "saturday": 5, "sunday": 6
    }
    
    clean_day = day.strip().lower()
    if clean_day not in weekdays:
        raise ValueError(f"Invalid day selection: '{day}'.")
    
    wait = WebDriverWait(driver, 10)

    today_date_element = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "Schedule_scheduleTitle__zfZxg")))
    raw_date_text = today_date_element.text.split(":")[1].replace(")", "").strip()
    base_date = datetime.strptime(raw_date_text, "%d/%m/%Y")

    days_until = (weekdays[clean_day] - base_date.weekday() + 7) % 7
    
    if days_until == 0 and datetime.today().strftime("%H:%M") > normalized_time:
        days_until = 7
            
    target_date = (base_date + timedelta(days=days_until)).strftime("%Y-%m-%d")

    class_map = {
        "07:00": {"class": "yoga", "code": "0700"},
        "08:00": {"class": "spin", "code": "0800"},
        "09:00": {"class": "hiit", "code": "0900"},
        "17:00": {"class": "yoga", "code": "1700"},
        "18:00": {"class": "spin", "code": "1800"},
        "19:00": {"class": "hiit", "code": "1900"},
    }
    
    details = class_map.get(normalized_time)
    if not details:
        raise ValueError(f"No classes scheduled at the time block: {normalized_time}")
        
    generated_id = f"book-button-{details['class']}-{target_date}-{details['code']}"
    print(f"[ACTION] Built Element Key: {generated_id}")
    
    return generated_id



retry(login, 5, "Login Phase", EMAIL, PASSWORD)

day_class = input("Enter which day you want to book (e.g., Monday): ")
time_class = input("Enter the time of the class (e.g., 7 AM): ")

id_booking = process_targeted_booking(day=day_class, time_str=time_class)

retry(execute_booking_action, 6, "Booking phase", id_booking)

print("\n========== RUN TIME SUMMARY ==========")
print(f"New bookings made          : {metrics['classes_booked']}")
print(f"Waitlists joined           : {metrics['waitlists_joined']}")
print(f"Already booked/waitlisted  : {metrics['already_booked_or_waitlisted']}")
print("======================================")