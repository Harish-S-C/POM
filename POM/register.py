##STEP1

# import time
# from selenium import webdriver
#
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver = webdriver.Chrome(options)
#
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("link text","Register").click()
# driver.find_element("id","gender-male").click()
# driver.find_element("id","FirstName").send_keys("Harish")
# driver.find_element("id","LastName").send_keys("Chikkammanavar")
# driver.find_element("id","Email").send_keys("harishsc10@gmail.com")
# driver.find_element("id","Password").send_keys("Harish@123")
# driver.find_element("id","ConfirmPassword").send_keys("Harish@123")


###############################################################################################
## STEP2

# import time
# from selenium import webdriver
#
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver = webdriver.Chrome(options)
#
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# class Register:
#
#     def click_on_reg_link(self):
#         driver.find_element("link text","Register").click()
#
#     def click_on_gender_male(self):
#         driver.find_element("id","gender-male").click()
#
#     def enter_firstname(self,fname):
#         driver.find_element("id","FirstName").send_keys(fname)
#
#     def enter_lastname(self,lname):
#         driver.find_element("id","LastName").send_keys(lname)
#
#     def enter_email(self,email):
#         driver.find_element("id","Email").send_keys(email)
#
#     def enter_password(self,pwd):
#         driver.find_element("id","Password").send_keys(pwd)
#
#     def enter_coonfirm_pwd(self,cpwd):
#         driver.find_element("id","ConfirmPassword").send_keys(cpwd)
#
#
# ## Execution Part
# reg_obj=Register()
# reg_obj.click_on_reg_link()
# reg_obj.click_on_gender_male()
# reg_obj.enter_firstname("Harish")
# reg_obj.enter_lastname("Chikkammanavar")
# reg_obj.enter_email("harishsc10@gmail.com")
# reg_obj.enter_password("Harish@123")
# reg_obj.enter_coonfirm_pwd("Harish@123")


# #################################################################################################
# ##STEP 3
#
# import time
# from selenium import webdriver
#
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver = webdriver.Chrome(options)
#
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# class Register:
#
#     def click_on_reg_link(self):
#         driver.find_element("link text","Register").click()
#
#     def click_on_gender_male(self):
#         driver.find_element("id","gender-male").click()
#
#     def enter_firstname(self,fname):
#         driver.find_element("id","FirstName").send_keys(fname)
#
#     def enter_lastname(self,lname):
#         driver.find_element("id","LastName").send_keys(lname)
#
#     def enter_email(self,email):
#         driver.find_element("id","Email").send_keys(email)
#
#     def enter_password(self,pwd):
#         driver.find_element("id","Password").send_keys(pwd)
#
#     def enter_coonfirm_pwd(self,cpwd):
#         driver.find_element("id","ConfirmPassword").send_keys(cpwd)
#
#
# ## Execution Part



#################################################################################################
##STEP 4



class Register:

    def __init__(self,driver):
        self.driver = driver

    def click_on_reg_link(self):
        self.driver.find_element("link text","Register").click()

    def click_on_gender_male(self):
        self.driver.find_element("id","gender-male").click()

    def enter_firstname(self,fname):
        self.driver.find_element("id","FirstName").send_keys(fname)

    def enter_lastname(self,lname):
        self.driver.find_element("id","LastName").send_keys(lname)

    def enter_email(self,email):
        self.driver.find_element("id","Email").send_keys(email)

    def enter_password(self,pwd):
        self.driver.find_element("id","Password").send_keys(pwd)

    def enter_coonfirm_pwd(self,cpwd):
        self.driver.find_element("id","ConfirmPassword").send_keys(cpwd)


## Execution Part

































