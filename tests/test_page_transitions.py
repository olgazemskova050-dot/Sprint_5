from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from constants import BASE_URL
from helpers import click_constructor_button, click_logout_button

class TestPageTransitions:
    """Тесты переходов между страницами"""
    
    def test_go_to_personal_account(self, driver):
        """Переход в личный кабинет"""
        driver.get(BASE_URL + "profile")
        # ИСПРАВЛЕНО: вместо time.sleep(1) используем ожидание
        WebDriverWait(driver, 10).until(
            EC.url_contains("profile")
        )
        assert "profile" in driver.current_url
    
    def test_go_from_profile_to_constructor_button(self, driver):
        """Переход из кабинета в конструктор по кнопке «Конструктор»"""
        driver.get(BASE_URL + "profile")
        WebDriverWait(driver, 10).until(
            EC.url_contains("profile")
        )
        click_constructor_button(driver)
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.MAIN_PAGE_HEADER)
        ).is_displayed()
    
    def test_go_from_profile_to_logo(self, driver):
        """Переход из кабинета в конструктор по логотипу"""
        driver.get(BASE_URL + "profile")
        WebDriverWait(driver, 10).until(
            EC.url_contains("profile")
        )
        driver.find_element(*Locators.LOGO).click()
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.MAIN_PAGE_HEADER)
        ).is_displayed()
    
    def test_logout(self, driver):
        """Выход из аккаунта"""
        driver.get(BASE_URL + "profile")
        WebDriverWait(driver, 10).until(
            EC.url_contains("profile")
        )
        click_logout_button(driver)
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.LOGIN_PAGE_HEADER)
        ).is_displayed()