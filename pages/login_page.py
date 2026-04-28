# Стандартные библиотеки
import os

# Сторонние библиотеки
import allure

# Локальные модули
from config.api_config import BASE_URL
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    """Page Object для страницы авторизации /login"""

    # URL страницы авторизации
    URL = f"{BASE_URL}/login"

    def __init__(self, driver):
        super().__init__(driver)

    def open_login_page(self):
        """Открывает страницу авторизации"""
        self.open_page()

    def should_be_loaded(self):
        """Проверяет, что страница авторизации загружена (поле логина видимо)"""
        self.check_visible(LoginPageLocators.login_input)

    def login(self, user: str = None, pwd: str = None):
        """Выполняет авторизацию"""
        with allure.step(f"Авторизуем пользователя {user or os.getenv('LOGIN')}"):
            self.type(LoginPageLocators.login_input, user or os.getenv('LOGIN'))
            self.type(LoginPageLocators.password_input, pwd or os.getenv('PASSWORD'))
            self.click(LoginPageLocators.login_button)