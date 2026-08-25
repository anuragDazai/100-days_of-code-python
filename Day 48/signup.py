from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

URL = "https://appbrewery.github.io/fake-newsletter-signup/"

config = webdriver.ChromeOptions()
config.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=config)
driver.maximize_window()
driver.get(URL)

first_n = driver.find_element(By.NAME,"fName")
second_n = driver.find_element(By.NAME, "lName")
email = driver.find_element(By.NAME, "email")
btn = driver.find_element(By.CSS_SELECTOR, ".btn-block")

first_n.send_keys("Dazai")
second_n.send_keys("Osamu")
email.send_keys("Dazai@osamumail.com")
btn.click()
