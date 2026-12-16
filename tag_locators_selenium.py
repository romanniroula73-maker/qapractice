from selenium import webdriver
options = webdriver.ChromeOptions()
options.add_argument("--incognito")

driver = webdriver.Chrome(options=options)
driver.set_window_size(1920, 1080)
driver.get("https://www.saucedemo.com/")


inputs =driver.find_elements("tag name","input")
print('TOTAL input FIELDS :',len(inputs))

#   id herna lai loop because its in array
for input in inputs:
    print("id:",input.get_attribute("id"))
    print("name:",input.get_attribute("name"))
    print("type:",input.get_attribute("type"))


inputs[0].send_keys("standard_user")
inputs[1].send_keys("standard_user")
if inputs[0].get_attribute("value")=="standard_user" and inputs[1].get_attribute("value")=="secret_sauce":
    print("sucess")
else :
    print("tala aauxa la result")
    inputs[1].clear()
    inputs[1].send_keys("secret_sauce")
    if inputs[1].get_attribute("value")=="secret_sauce":
        print("now it is true ")
    else :
        print("ajahai fale aayo lol")

#lu practice garum hai
username =driver.find_element("id","user-name")
password =driver.find_element("id","password")
username.clear()


# password.clear() note: ya lekhda clear bhyana



username.send_keys("standard_user")
password.clear()

password.send_keys("secret_sauce")
print("Username value:", username.get_attribute("value"))
print("Password value:", password.get_attribute("value"))

if username.get_attribute("value")=="standard_user" and password.get_attribute("value")=="secret_sauce":
    print("sucess task")
else:
    print("not sucess")
driver.quit()
