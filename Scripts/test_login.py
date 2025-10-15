# from POM.login import Login
#
# import time
# import pytest
# from selenium import webdriver
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
#
# @pytest.fixture()
# def setup():
#     driver = webdriver.Chrome(options)
#     driver.get("https://demowebshop.tricentis.com/")
#     driver.maximize_window()
#     time.sleep(2)
#     yield driver
#     driver.close()
#
#
# ## Execution Part
# ## setup --> driver --> webdriver.Chrome(opts)
#
# def test_demo_login(setup):
#     login_obj=Login(setup)
#     login_obj.click_on_login_link()
#     login_obj.enter_email("harishsc10@gmail.com")
#     login_obj.enter_password("Harish@123")




#########################################################################################
##STEP 7

from POM.login import Login
from generic_utilites.excel_utility import read_excel_data

path = r'D:\Python\page_object_model\external_files\data.xlsx'
login_data = read_excel_data(path, 'login')
print(login_data)           ## {'login_email': 'hari@gmail.com', 'login_pwd': 'hari@12345'}

def test_demo_login(setup):
    login_obj=Login(setup)
    login_obj.click_on_login_link()
    login_obj.enter_email(login_data['login_email'])
    login_obj.enter_password(login_data['login_pwd'])
