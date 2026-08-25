from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys # some keys have special constants saved in code so we import them to use.

driver_config = webdriver.ChromeOptions()
driver_config.add_experimental_option("detach", True)

URL = "https://en.wikipedia.org/wiki/Main_Page"

chrome = webdriver.Chrome(options=driver_config)
chrome.maximize_window()
chrome.get(URL)

articles = chrome.find_element(By.CSS_SELECTOR, "#mwDg span") # getting hold of the element literally.
# articles.click()

click = chrome.find_element(By.LINK_TEXT, "Kenny Dalglish")
# click.click()

search = chrome.find_element(By.NAME, "search")

# sending keys or writing something on a search bar by tappin into the search bar using find element by name.
search.send_keys("Python", Keys.ENTER)# this really click on the search bar and then start typing what's written here.



print(articles.text)