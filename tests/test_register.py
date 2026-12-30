from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from data.data import Data
from generators import generate_random_email, generate_random_password

# Успешная регистрация


class TestRegister:
    def test_successful_registration(self, driver):

        driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(*LoginPageLocators.AUTH_LINK_CLASS_NAME).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (RegisterPageLocators.HEADING_REG_XPATH)))

        driver.find_element(
            *RegisterPageLocators.INPUT_NAME_REG_XPATH).send_keys(*Data.NAME)
        driver.find_element(
            *RegisterPageLocators.INPUT_EMAIL_REG_XPATH).send_keys(generate_random_email())
        driver.find_element(
            *RegisterPageLocators.INPUT_PASS_REG_XPATH).send_keys(generate_random_password())
        driver.find_element(
            *RegisterPageLocators.REGISTER_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        assert driver.current_url == "https://stellarburgers.education-services.ru/login"

        driver.quit()
    #  Ошибкa для некорректного пароля

    def test_registration_incorrect_password_error(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_XPATH).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (LoginPageLocators.HEADING_LOG_XPATH)))

        driver.find_element(*LoginPageLocators.AUTH_LINK_CLASS_NAME).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
            (RegisterPageLocators.HEADING_REG_XPATH)))

        driver.find_element(
            *RegisterPageLocators.INPUT_NAME_REG_XPATH).send_keys(Data.NAME)
        driver.find_element(
            *RegisterPageLocators.INPUT_EMAIL_REG_XPATH).send_keys(generate_random_email())
        driver.find_element(
            *RegisterPageLocators.INPUT_PASS_REG_XPATH).send_keys('000')
        driver.find_element(
            *RegisterPageLocators.REGISTER_BUTTON_XPATH).click()

        assert driver.find_element(
            *RegisterPageLocators.INCORRECT_PASSWORD_ERROR_XPATH).text == 'Некорректный пароль'

        driver.quit()
