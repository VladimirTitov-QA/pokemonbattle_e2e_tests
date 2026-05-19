# Сторонние библиотеки
import allure
import pytest

# Локальные модули
from pages.trainer_page import TrainerPage
from config.api_config import TRAINER_URL
from locators.trainer_page_locators import TrainerPageLocators


@allure.suite("Скриншот-тесты страницы тренера")
class TestScreenshotTrainerPage:

    @allure.title("Скриншот карточки характеристик тренера")
    @allure.tag("TrainerPage", "Screenshot")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.positive
    def test_trainer_card_screenshot(self, authorized_user, screenshot_test):
        """
        Шаги:
        1. Перейти на страницу тренера
        2. Дождаться загрузки страницы
        3. Сделать скриншот карточки характеристик тренера
        4. Сравнить с эталоном (скрыв часто меняющиеся элементы)
        """
        # Шаг 1: Открываем страницу тренера
        with allure.step(f"Переходим на страницу тренера {TRAINER_URL}"):
            trainer_page = TrainerPage(authorized_user)
            trainer_page.open_trainer_page()
            trainer_page.should_be_loaded()

        # Шаг 2-3: Делаем скриншот карточки тренера
        with allure.step("Делаем скриншот карточки тренера"):
            screenshot_test(
                driver=authorized_user,
                name="trainer_card.png",
                element=TrainerPageLocators.trainer_card,
                # Скрываем часто меняющиеся элементы
                mask=[
                    TrainerPageLocators.pokeballs_count,     # количество покеболов
                    TrainerPageLocators.pokeballs_slides,    # полоска прогресса покеболов
                    TrainerPageLocators.trainer_level,       # уровень тренера
                    TrainerPageLocators.level_slides,        # полоска прогресса уровня
                    TrainerPageLocators.achievements_icons,  # иконки ачивок
                ]
            )
