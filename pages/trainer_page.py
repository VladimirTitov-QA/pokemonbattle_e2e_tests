# Локальные модули
from config.api_config import TRAINER_URL
from pages.base_page import BasePage
from locators.trainer_page_locators import TrainerPageLocators


class TrainerPage(BasePage):
    """Page Object для страницы тренера /trainer/{id}"""

    # URL страницы тренера
    URL = TRAINER_URL

    def __init__(self, driver):
        super().__init__(driver)

    def open_trainer_page(self):
        """Открывает страницу тренера"""
        self.open_page()

    def should_be_loaded(self):
        """Проверяет, что страница тренера загружена (блок Premium виден)"""
        self.check_visible(TrainerPageLocators.premium_button)

    def click_premium_button(self):
        """Кликает по кнопке Premium"""
        self.click(TrainerPageLocators.premium_button)

    def get_achievement_element(self):
        """Возвращает элемент ачивки «Начало большого пути»"""
        return self.find_visible(TrainerPageLocators.beginning_achievement)

    def is_achievement_active(self):
        """Проверяет, активна ли ачивка (имеет класс active)"""
        achievement = self.get_achievement_element()
        classes = achievement.get_attribute("class")
        return "active" in classes
