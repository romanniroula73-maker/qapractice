from selenium import webdriver
options=webdriver.ChromeOptions()
options.add_argument("--incognito")

driver = webdriver.Chrome(options=options)

driver.get("https://saucedemo.com/")

#locators by id (id bata find garney)
username =driver.find_element("id","user-name")
username.send_keys("standard_user")
# check if username is created or not (aafai print na garney alwasy check garney)




if username.get_attribute("value")=="standard_user":
    print("username entered sucessful")
else:
    print ("username is not entered ")

password =driver.find_element("id","password")
password.send_keys("secret_sauce")
if password.get_attribute("value")=="secret_sauce":
    print("password entered sucessful")
else :
    print ("password is not entered ")



 # locators by name
username12 =driver.find_element("name","user-name")
username12.clear()
username12.send_keys("standard_user")
password12 =driver.find_element("name","password")
password12.clear()
password12.send_keys("secret_sauce")
if password12.get_attribute("value")=="secret_sauce" and username12.get_attribute("value")=="standard_user":
     print("username12 and password12  entered sucessful")
else:
    print ("password and username is not entered ")


#locators by class
usernamebyclass =driver.find_element("class name","input_error")
usernamebyclass.clear()
usernamebyclass.send_keys("standard_user")
passwordbyclass =driver.find_elements("class name","input_error")[1]
passwordbyclass.clear()
passwordbyclass.send_keys("secret_sauce")
if passwordbyclass.get_attribute("value")=="secret_sauce" and usernamebyclass.get_attribute("value")=="standard_user":
    print("CLASS LOCATOR :TRUE")
else:
    print("class locator :false")




driver.quit()
