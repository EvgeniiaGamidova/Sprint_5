import pytest
from selenium import webdriver


@pytest.fixture(scope='function')
def driver():

    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()
