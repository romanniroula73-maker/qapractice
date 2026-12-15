
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

options = webdriver.ChromeOptions()
options.add_argument("--incognito")

service = Service(
    r"C:\Users\hddfc\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe"
)

driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.google.com")
driver.refresh()

driver.get("https://youtube.com")
driver.back()
driver.forward()
driver.set_window_size(1920, 1080)

print("Page Title:", driver.title)
print("Current URL:", driver.current_url)

driver.quit()
