import time
import pytest
from selenium import webdriver

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")

@pytest.fixture()
def setup():
    driver = webdriver.Chrome(options)
    driver.get("https://demowebshop.tricentis.com/")
    driver.maximize_window()
    time.sleep(2)
    yield driver
    driver.close()

## Execution Part
## setup --> driver --> webdriver.Chrome(opts)