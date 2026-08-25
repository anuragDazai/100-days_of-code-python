'''
selenium/                                     (Main package)

├── webdriver/                                (Controls web browsers)
│   │
│   ├── Chrome()                              (Creates and controls a Chrome browser)
│   ├── Firefox()                             (Creates and controls a Firefox browser)
│   ├── Edge()                                (Creates and controls a Microsoft Edge browser)
│   ├── Safari()                              (Creates and controls a Safari browser)
│   ├── Remote()                              (Controls browsers running on another machine)
│   │
│   ├── ChromeOptions()                       (Configure Chrome before launching)
│   ├── FirefoxOptions()                      (Configure Firefox before launching)
│   ├── EdgeOptions()                         (Configure Edge before launching)
│   │
│   ├── ChromeService()                       (Manages ChromeDriver process)
│   ├── FirefoxService()                      (Manages GeckoDriver process)
│   └── EdgeService()                         (Manages EdgeDriver process)
│
├── common/                                   (Objects shared across Selenium)
│   │
│   ├── By                                    (Different ways to locate HTML elements)
│   │   ├── ID
│   │   ├── NAME
│   │   ├── CLASS_NAME
│   │   ├── TAG_NAME
│   │   ├── CSS_SELECTOR
│   │   ├── XPATH
│   │   └── LINK_TEXT
│   │
│   ├── Keys                                  (Keyboard keys like ENTER, TAB, ESC)
│   │
│   ├── ActionChains()                        (Mouse & keyboard automation)
│   │   ├── click()
│   │   ├── double_click()
│   │   ├── context_click()
│   │   ├── move_to_element()
│   │   ├── drag_and_drop()
│   │   └── perform()
│   │
│   └── Alert                                (Represents browser alert dialogs)
│
├── support/                                  (Helper utilities)
│   │
│   ├── ui/
│   │   ├── WebDriverWait()                   (Wait until something happens)
│   │   └── Select()                          (Work with <select> dropdown menus)
│   │
│   └── expected_conditions (EC)              (Conditions used with WebDriverWait)
│       ├── presence_of_element_located()
│       ├── visibility_of_element_located()
│       ├── element_to_be_clickable()
│       ├── title_contains()
│       └── url_contains()
│
├── exceptions/                               (Errors Selenium can raise)
│   │
│   ├── NoSuchElementException                (Element doesn't exist)
│   ├── TimeoutException                      (Wait timed out)
│   ├── ElementClickInterceptedException      (Something blocked the click)
│   ├── StaleElementReferenceException        (Element changed after finding it)
│   └── InvalidSelectorException              (Bad CSS/XPath selector)
│
└── webdriver.Chrome()                        (Returns a Chrome WebDriver object)
    │
    ├── get(url)                              (Open a webpage)
    ├── back()                                (Go back)
    ├── forward()                             (Go forward)
    ├── refresh()                             (Refresh page)
    ├── close()                               (Close current tab)
    ├── quit()                                (Close entire browser)
    │
    ├── find_element()                        (Find a single element)
    ├── find_elements()                       (Find multiple elements)
    │
    ├── execute_script()                      (Run JavaScript)
    ├── save_screenshot()                     (Take screenshot)
    ├── implicitly_wait()                     (Global wait)
    │
    ├── page_source                           (Get rendered HTML)
    ├── title                                 (Get page title)
    ├── current_url                           (Get current URL)
    ├── current_window_handle                 (Current browser tab)
    ├── window_handles                        (All browser tabs)
    │
    ├── switch_to.window()                    (Switch browser tab)
    ├── switch_to.frame()                     (Switch iframe)
    └── switch_to.alert()                     (Switch alert dialog)'''