from selenium import webdriver
from selenium.webdriver.chrome.options import Options
options = Options()

options.add_argument("--incognito")
driver = webdriver.Chrome(options=options)

driver.get("https://www.google.com")

print("Page Title:", driver.title)

driver.quit()