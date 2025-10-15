##STEP1


# import time
# from selenium import webdriver
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver = webdriver.Chrome(options)
#
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("link text","Log in").click()
# driver.find_element("id","Email").send_keys("harishsc10@gmail.com")
# driver.find_element("id","Password").send_keys("Harish@123")


################################################################################################

##STEP2

# import time
# from selenium import webdriver
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver = webdriver.Chrome(options)
#
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# class Login:
#
#     def click_on_login_link(self):
#         driver.find_element("link text","Log in").click()
#
#     def enter_email(self,email):
#         driver.find_element("id","Email").send_keys(email)
#
#     def enter_password(self,pwd):
#         driver.find_element("id","Password").send_keys(pwd)
#
#
# ## Execution Part
# login_obj=Login()
# login_obj.click_on_login_link()
# login_obj.enter_email("harishsc10@gmail.com")
# login_obj.enter_password("Harish@123")


#################################################################################################
# ##STEP 3
#
# import time
# from selenium import webdriver
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver = webdriver.Chrome(options)
#
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# class Login:
#
#     def click_on_login_link(self):
#         driver.find_element("link text","Log in").click()
#
#     def enter_email(self,email):
#         driver.find_element("id","Email").send_keys(email)
#
#     def enter_password(self,pwd):
#         driver.find_element("id","Password").send_keys(pwd)
#
#
# ## Execution Part

########################################################################################
##STEP 4


class Login:

    def __init__(self, driver):
        self.driver = driver  ## self.driver --> driver --> webdriver.Chrome(opts)

    def click_on_login_link(self):
        self.driver.find_element("link text","Log in").click()

    def enter_email(self,email):
        self.driver.find_element("id","Email").send_keys(email)

    def enter_password(self,pwd):
        self.driver.find_element("id","Password").send_keys(pwd)


## Execution Part

