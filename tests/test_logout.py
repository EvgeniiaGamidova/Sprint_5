from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators import MainPageLocators, LoginPageLocators, PersonalAccPassPageLocators
from data.data import Data

# Выход по кнопке «Выйти» в личном кабинете


class TestLogout:
    def test_logout_from_personal_account(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(
            *LoginPageLocators.INPUT_EMAIL_LOG_XPATH).send_keys(Data.EMAIL)
        driver.find_element(
            *LoginPageLocators.INPUT_PASS_LOG_XPATH).send_keys(Data.PASSWORD)
        driver.find_element(*LoginPageLocators.SUBMIT_LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (MainPageLocators.ORDER_BUTTON_XPATH)))

        driver.find_element(
            *MainPageLocators.PERSONAL_ACCOUNT_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (PersonalAccPassPageLocators.LOGOUT_BUTTON_XPATH)))

        driver.find_element(
            *PersonalAccPassPageLocators.LOGOUT_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
