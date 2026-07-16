from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from constants import BASE_URL, FORGOT_PASSWORD_PAGE, LOGIN_PAGE
from helpers import register_user  # Импортируем helper

class TestAuthorization:
    """Тесты входа"""
    
    def test_login_via_main_page_button(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        email, password = register_user(driver)
        driver.get(BASE_URL)
        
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
        """Вход через кнопку «Личный кабинет» (через прямой URL)"""
        email, password = register_user(driver)
        
        # Используем константу LOGIN_PAGE
        driver.get(LOGIN_PAGE)
        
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
        email, password = register_user(driver)
        driver.get(BASE_URL)
        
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
        email, password = register_user(driver)
        
        # ИСПРАВЛЕНО: используем константу
        driver.get(FORGOT_PASSWORD_PAGE)
        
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