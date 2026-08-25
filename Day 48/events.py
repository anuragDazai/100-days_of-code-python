from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://www.python.org/"

driver_options = webdriver.ChromeOptions()
driver_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=driver_options)
driver.get(URL)

schedule = {}

event_time = driver.find_elements(By.CSS_SELECTOR,'.event-widget time')# returns individual li elements objects.
event_text = driver.find_elements(By.CSS_SELECTOR,'.event-widget li a')

events = {event_time[i].text:event_text[i].text for i in range(len(event_time))}

print(events)