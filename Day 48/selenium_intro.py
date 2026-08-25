from selenium import webdriver
from selenium.webdriver.common.by import By

driver_options = webdriver.ChromeOptions() # it configures the function we gonna do and configures the chrome we're going to use.
driver_options.add_experimental_option("detach", True)# Chrome has hundreds of hidden settings. Google labels some as experimental. They'r not part of the stable API.

URL = "https://www.amazon.in/Lenovo-13700HX-5050-8GB-Windows-83JE00U7IN/dp/B0FLDRBZC6/ref=sr_1_7?sr=8-7"

# driver = webdriver.Chrome(options=driver_options) # open chorme using these settings.
# driver.get("https://x.com/home")

driver = webdriver.Chrome(options=driver_options) # it opens chrome and setup the env for communication to the browser.
driver.get(URL) # it simply loads the url nothing else and once fully loaded it returns true and next codes executes

price_element = driver.find_element(
    By.CSS_SELECTOR,
    ".a-price-whole"
)

price = int(
    price_element.get_attribute("textContent")
                 .replace(",", "")
                 .strip(".")
)

print(price)


''''
                You
                 │
                 ▼
          Python Program
                 │
                 ▼
      Selenium (The Director)
                 │   
                 ▼
   WebDriver (The Translator)
                 │
                 ▼
      Chrome (The Actor)
                 │
                 ▼
        Amazon Website
                 │
                 ▼
        HTML + CSS + JS
                 │
                 ▼
      Chrome Renders Page
                 │
                 ▼
       Selenium Reads Result
                 │
                 ▼
            Python Gets Data'''