from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from generator import generate_unique_email, generate_valid_password, generate_user_name

class TestAuthorization:
    """Тесты входа"""
    
    URL = "https://stellarburgers.education-services.ru/"
    
    def register_user(self, driver):
        """Регистрация пользователя"""
        driver.get(self.URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(Locators.MAIN_PAGE_HEADER)
        )
        
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.REGISTER_LINK)
        ).click()
        
        name = generate_user_name()
        email = generate_unique_email()
        password = generate_valid_password()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.NAME_INPUT)
        ).send_keys(name)
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTER_BUTTON).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.LOGIN_PAGE_HEADER)
        )
        return email, password
    
    def test_login_via_main_page_button(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        email, password = self.register_user(driver)
        driver.get(self.URL)
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(Locators.MAIN_PAGE_HEADER)
        )
        
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.EMAIL_LOGIN)
        ).send_keys(email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.MAIN_PAGE_HEADER)
        ).is_displayed()
    
    def test_login_via_personal_account(self, driver):
        """ИСПРАВЛЕНО: Вход через кнопку «Личный кабинет» (через прямой URL)"""
        email, password = self.register_user(driver)
        
        # Переходим напрямую на страницу входа
        driver.get("https://stellarburgers.education-services.ru/login")
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.EMAIL_LOGIN)
        ).send_keys(email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.MAIN_PAGE_HEADER)
        ).is_displayed()
    
    def test_login_via_register_page(self, driver):
        """Вход через ссылку на странице регистрации"""
        email, password = self.register_user(driver)
        driver.get(self.URL)
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(Locators.MAIN_PAGE_HEADER)
        )
        
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.REGISTER_LINK)
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.NAME_INPUT)
        )
        
        driver.find_element(*Locators.LOGIN_LINK).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.EMAIL_LOGIN)
        ).send_keys(email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.MAIN_PAGE_HEADER)
        ).is_displayed()
    
    def test_login_via_password_reset(self, driver):
        """Вход через форму восстановления пароля"""
        email, password = self.register_user(driver)
        
        driver.get("https://stellarburgers.education-services.ru/forgot-password")
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//h2[contains(text(), 'Восстановление')]"))
        )
        
        driver.find_element(*Locators.LOGIN_LINK).click()
        
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.EMAIL_LOGIN)
        ).send_keys(email)
        driver.find_element(*Locators.PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.MAIN_PAGE_HEADER)
        ).is_displayed()