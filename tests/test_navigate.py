from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators import MainPageLocators, LoginPageLocators

# Переход по клику на «Личный кабинет»:


def test_navigate_to_personal_account(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (LoginPageLocators.HEADING_LOG_XPATH)))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'


# Переход из личного кабинета в конструктор по клику на «Конструктор»
def test_navigate_from_account_to_constructor_button(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (LoginPageLocators.HEADING_LOG_XPATH)))

    driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON_XPATH).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.HEADING_CONSTRUCTOR_XPATH)))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'


# Переход из личного кабинета в конструктор по клику на логотип Stellar Burgers
def test_navigate_from_account_to_logo(driver):
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (LoginPageLocators.HEADING_LOG_XPATH)))

    driver.find_element(*MainPageLocators.LOGO_XPATH).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.HEADING_CONSTRUCTOR_XPATH)))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'
