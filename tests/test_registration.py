from locators import Locators
from generator import generate_user_name, generate_unique_email, generate_valid_password, generate_invalid_password
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from constants import BASE_URL  # ДОБАВЛЕН ИМПОРТ

class TestRegistration:
    """Тесты регистрации"""
    
    # URL = "https://stellarburgers.education-services.ru/"  ← УДАЛИТЬ!
    
    def test_successful_registration(self, driver):
        """Успешная регистрация"""
        driver.get(BASE_URL)  # ИСПРАВЛЕНО
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.REGISTER_LINK)).click()
        
        name = generate_user_name()
        email = generate_unique_email()
        password = generate_valid_password()
        
        driver.find_element(*Locators.NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTER_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.LOGIN_PAGE_HEADER)
        ).is_displayed()
    
    def test_registration_with_invalid_password(self, driver):
        """Ошибка для некорректного пароля"""
        driver.get(BASE_URL)  # ИСПРАВЛЕНО
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.REGISTER_LINK)).click()
        
        name = generate_user_name()
        email = generate_unique_email()
        invalid_password = generate_invalid_password()
        
        driver.find_element(*Locators.NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(invalid_password)
        driver.find_element(*Locators.REGISTER_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PASSWORD_ERROR)
        ).is_displayed()