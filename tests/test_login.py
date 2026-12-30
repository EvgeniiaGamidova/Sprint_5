from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators import ForgotPassPageLocators, MainPageLocators, LoginPageLocators, RegisterPageLocators
from data.data import Data

#  Вход по кнопке «Войти в аккаунт» на главной:


class TestLogin:
    def test_login_main_page_button(self, driver):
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

        assert driver.find_element(
            *MainPageLocators.ORDER_BUTTON_XPATH).is_displayed()

    def test_login_personal_account_button(self, driver):
        driver.find_element(
            *MainPageLocators.PERSONAL_ACCOUNT_BUTTON_XPATH).click()
        driver.find_element(
            *LoginPageLocators.INPUT_EMAIL_LOG_XPATH).send_keys(Data.EMAIL)
        driver.find_element(
            *LoginPageLocators.INPUT_PASS_LOG_XPATH).send_keys(Data.PASSWORD)
        driver.find_element(*LoginPageLocators.SUBMIT_LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (MainPageLocators.ORDER_BUTTON_XPATH)))

        assert driver.find_element(
            *MainPageLocators.ORDER_BUTTON_XPATH).is_displayed()

    def test_login_registration_form_button(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(*LoginPageLocators.AUTH_LINK_CLASS_NAME).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (RegisterPageLocators.HEADING_REG_XPATH)))

        driver.find_element(*RegisterPageLocators.LOGIN_LINK_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(
            *LoginPageLocators.INPUT_EMAIL_LOG_XPATH).send_keys(Data.EMAIL)
        driver.find_element(
            *LoginPageLocators.INPUT_PASS_LOG_XPATH).send_keys(Data.PASSWORD)
        driver.find_element(*LoginPageLocators.SUBMIT_LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (MainPageLocators.ORDER_BUTTON_XPATH)))

        assert driver.find_element(
            *MainPageLocators.ORDER_BUTTON_XPATH).is_displayed()

    def test_login_password_recovery_form_button(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(*LoginPageLocators.LINK_FORGOT_PASS_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (ForgotPassPageLocators.HEADING_FORGOT_XPATH)))

        driver.find_element(
            *ForgotPassPageLocators.LOGIN_LINK_FROM_FORGOT__PASS_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(
            *LoginPageLocators.INPUT_EMAIL_LOG_XPATH).send_keys(Data.EMAIL)
        driver.find_element(
            *LoginPageLocators.INPUT_PASS_LOG_XPATH).send_keys(Data.PASSWORD)
        driver.find_element(*LoginPageLocators.SUBMIT_LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (MainPageLocators.ORDER_BUTTON_XPATH)))

        assert driver.find_element(
            *MainPageLocators.ORDER_BUTTON_XPATH).is_displayed()
