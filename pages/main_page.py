# Локальные модули
from config.api_config import BASE_URL
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    """Page Object для главной страницы"""

    # URL главной страницы
    URL = BASE_URL

    def __init__(self, driver):
        super().__init__(driver)

    def open_main_page(self):
        """Открывает главную страницу"""
        self.open_page()

    def should_be_loaded(self):
        """Проверяет, что главная страница загружена (карточка тренера видна)"""
        self.check_visible(MainPageLocators.trainer_card_id)

    def click_trainer_card(self):
        """Кликает по карточке тренера"""
        self.click(MainPageLocators.trainer_card_id)
