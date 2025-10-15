# import pytest

# from POM.register import Register

# import time
# import pytest
# from selenium import webdriver
#
# options = webdriver.ChromeOptions()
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
# ## Execution Part
# ## setup --> driver --> webdriver.Chrome(opts)
#
# def test_demo_reg(setup):
#     reg_obj=Register(setup)
#     reg_obj.click_on_reg_link()
#     reg_obj.click_on_gender_male()
#     reg_obj.enter_firstname("Harish")
#     reg_obj.enter_lastname("Chikkammanavar")
#     reg_obj.enter_email("harishsc10@gmail.com")
#     reg_obj.enter_password("Harish@123")
#     reg_obj.enter_coonfirm_pwd("Harish@123")


########################################################################
## STEP 6

# from POM.register import Register
#
#
# def test_demo_reg(setup):
#     reg_obj=Register(setup)
#     reg_obj.click_on_reg_link()
#     reg_obj.click_on_gender_male()
#     reg_obj.enter_firstname("Harish")
#     reg_obj.enter_lastname("Chikkammanavar")
#     reg_obj.enter_email("harishsc10@gmail.com")
#     reg_obj.enter_password("Harish@123")
#     reg_obj.enter_coonfirm_pwd("Harish@123")

########################################################################
## STEP 7

from POM.register import Register
from  generic_utilites.excel_utility import read_excel_data

path = r'D:\Python\page_object_model\external_files\data.xlsx'
reg_data = read_excel_data(path, 'reg')
print(reg_data)


def test_demo_reg(setup):
    reg_obj=Register(setup)
    reg_obj.click_on_reg_link()
    reg_obj.click_on_gender_male()
    reg_obj.enter_firstname(reg_data['firstname'])
    reg_obj.enter_lastname(reg_data['lastname'])
    reg_obj.enter_email(reg_data['reg_email'])
    reg_obj.enter_password(reg_data['reg_pwd'])
    reg_obj.enter_coonfirm_pwd(reg_data['confirm_pwd'])