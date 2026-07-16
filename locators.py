from selenium.webdriver.common.by import By

class Locators:
    """Все локаторы для Stellar Burgers"""
    
    # ======== ГЛАВНАЯ СТРАНИЦА ========
    MAIN_PAGE_HEADER = (By.XPATH, "//h1[contains(text(), 'Соберите бургер')]")
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    
    # ИСПРАВЛЕНО: Личный кабинет - ищем по классу и тексту
    PERSONAL_ACCOUNT = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and contains(text(), 'Личный кабинет')]")
    
    # ИСПРАВЛЕНО: Конструктор
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and contains(text(), 'Конструктор')]")
    
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")
    
    # ======== КОНСТРУКТОР ========
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")
    ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc')]//span")
    
    # ======== РЕГИСТРАЦИЯ ========
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")
    
    # ======== ВХОД ========
    LOGIN_PAGE_HEADER = (By.XPATH, "//h2[text()='Вход']")
    EMAIL_LOGIN = (By.XPATH, "//input[@name='name']")
    PASSWORD_LOGIN = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    # В разделе ВХОД добавьте:
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
    
    # ======== ЛИЧНЫЙ КАБИНЕТ ========
    PROFILE_HEADER = (By.XPATH, "//a[text()='Профиль']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")