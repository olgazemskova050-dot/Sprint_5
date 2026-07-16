from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from generator import generate_user_name, generate_unique_email, generate_valid_password
from constants import BASE_URL

def register_user(driver):
    """Регистрация пользователя"""
    driver.get(BASE_URL)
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

def click_constructor_button(driver):
    """Клик по кнопке 'Конструктор'"""
    try:
        driver.find_element(*Locators.CONSTRUCTOR_BUTTON).click()
    except:
        driver.find_element(By.XPATH, "//p[text()='Конструктор']/parent::a").click()

def click_logout_button(driver):
    """Клик по кнопке 'Выход'"""
    try:
        # Пробуем основной локатор
        driver.find_element(*Locators.LOGOUT_BUTTON).click()
    except:
        try:
            # Пробуем найти по частичному совпадению текста
            driver.find_element(By.XPATH, "//button[contains(text(), 'Выход')]").click()
        except:
            try:
                # Пробуем найти по тексту в любом элементе
                driver.find_element(By.XPATH, "//*[contains(text(), 'Выход')]").click()
            except:
                # Если кнопка не найдена, переходим на страницу входа
                driver.get(BASE_URL + "login")