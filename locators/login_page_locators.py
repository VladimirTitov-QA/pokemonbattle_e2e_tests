# Сторонние библиотеки
from selenium.webdriver.common.by import By


class LoginPageLocators:
    """Локаторы для страницы авторизации /login"""

    # Поле ввода логина
    login_input = (By.ID, 'k_email')

    # Поле ввода пароля
    password_input = (By.ID, 'k_password')

    # Кнопка входа
    login_button = (By.CLASS_NAME, "k_form_send_auth")
