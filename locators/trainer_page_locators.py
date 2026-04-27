# Сторонние библиотеки
from selenium.webdriver.common.by import By


class TrainerPageLocators:
    """Локаторы для страницы тренера /trainer/{id}"""

    # Кнопка/блок перехода в раздел Premium
    premium_button = (By.CSS_SELECTOR, "[data-qa='premium']")

    # Ачивка "Начало большого пути"
    beginning_achievement = (By.CSS_SELECTOR, ".achievements_icon.beginning-icon")