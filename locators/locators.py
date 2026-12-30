from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка'Войти в аккаунт' на главной странице
    LOGIN_BUTTON_XPATH = (By.XPATH, ".//button[text()='Войти в аккаунт']")

    # Кнопка 'Оформить заказ' на главной странице
    ORDER_BUTTON_XPATH = (By.XPATH, ".//button[text()='Оформить заказ']")

    # Кнопка "Личный кабинет" на главной странице
    PERSONAL_ACCOUNT_BUTTON_XPATH = (By.XPATH, "//a[@href='/account']")

    # Кнопка "Конструктор" на главной странице
    CONSTRUCTOR_BUTTON_XPATH = (
        By.XPATH, "//a[@href='/'][.//p[normalize-space()='Конструктор']]")

    # Логотип
    LOGO_XPATH = (By.XPATH, "//a[@href='/' and not(.//p)]")

    # Заголовок "Соберите бургер" на главной странице
    HEADING_CONSTRUCTOR_XPATH = (
        By.XPATH, "//h1[normalize-space()='Соберите бургер']")


class LoginPageLocators:

    # Ссылка "Восстановить пароль" на странице логина
    AUTH_LINK_CLASS_NAME = (By.CLASS_NAME, 'Auth_link__1fOlj')

    # Заголовок "Вход" на странице логина
    HEADING_LOG_XPATH = (By.XPATH, ".//h2[text()='Вход']")

    # Инпут "Имя" на странице логина
    INPUT_EMAIL_LOG_XPATH = (
        By.XPATH, ".//label[text()='Email']/following-sibling::input")

    # Инпут 'Пароль' на странице логина
    INPUT_PASS_LOG_XPATH = (By.XPATH, ".//input[@name='Пароль']")

    # Кнопка 'Войти' на странице логина
    SUBMIT_LOGIN_BUTTON_XPATH = (By.XPATH, ".//button[text()='Войти']")

    # Ссылка "Зарегистрироваться" на странице логина
    LINK_FORGOT_PASS_XPATH = (
        By.XPATH, "//a[@href='/forgot-password']")


class RegisterPageLocators:
    #  Заголовок "Регистрация" на странице регистрации
    HEADING_REG_XPATH = (By.XPATH, ".//h2[text()='Регистрация']")

    # Инпут "Имя" на странице регистрации
    INPUT_NAME_REG_XPATH = (
        By.XPATH, ".//label[text()='Имя']/following-sibling::input")

    # Инпут "Email" на странице регистрации
    INPUT_EMAIL_REG_XPATH = (
        By.XPATH, ".//label[text()='Email']/following-sibling::input")

    # Инпут "Пароль" на странице регистрации
    INPUT_PASS_REG_XPATH = (By.XPATH, ".//input[@name='Пароль']")

    # Кнопка "Зарегистрироваться" на странице регистрации
    REGISTER_BUTTON_XPATH = (
        By.XPATH, ".//button[text()='Зарегистрироваться']")
    # Ошибка "Некорректный пароль"
    INCORRECT_PASSWORD_ERROR_XPATH = (
        By.XPATH, ".//p[text()='Некорректный пароль']")

    # Ссылка "Войти" на странице регистрации
    LOGIN_LINK_XPATH = (By.XPATH, "//a[@href='/login']")


class ForgotPassPageLocators:
    # Ссылка "Войти" на странице восстановления пароля
    LOGIN_LINK_FROM_FORGOT__PASS_XPATH = (
        By.XPATH, "//a[@href='/login']")

    # Заголовок "Восстановление пароля" на странице восстановления пароля
    HEADING_FORGOT_XPATH = (
        By.XPATH, "//h2[normalize-space()='Восстановление пароля']")


class PersonalAccPassPageLocators:
    # Кнопка "Выйти" в личном кабинете
    LOGOUT_BUTTON_XPATH = (
        By.XPATH,
        "//button[contains(@class, 'Account_button__') and normalize-space()='Выход']")


class ConstructorPageLocators:
    # Вкладка «Булки» в конструкторе
    BUNS_SECTION_XPATH = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab__')][.//span[normalize-space()='Булки']]")

    # Вкладка «Соусы» в конструкторе
    SAUSES_SECTION_XPATH = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab__')][.//span[normalize-space()='Соусы']]")

    # Вкладка «Начинки» в конструкторе
    FILLINGS_SECTION_XPATH = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab__')][.//span[normalize-space()='Начинки']]")
