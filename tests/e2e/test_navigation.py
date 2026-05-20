# Сторонние библиотеки
import allure
import pytest

# Локальные модули
from config.api_config import BASE_URL, PREMIUM_URL, TRAINER_URL
from data.test_trainer_data import TRAINER_ID
from pages.main_page import MainPage
from pages.trainer_page import TrainerPage


@allure.suite("UI тесты навигации")
class TestNavigation:

    # ========== ТЕСТ 1: Переход на страницу тренера с главной ==========
    @allure.title("Переход на страницу тренера с главной страницы")
    @allure.tag("MainPage", "TrainerPage")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    @pytest.mark.ui
    def test_go_to_trainer_page_from_main(self, authorized_user):
        """
        Шаги:
        1. Открыть главную страницу
        2. Найти элемент с ID тренера в шапке и кликнуть
        3. Проверить, что URL изменился на TRAINER_URL
        """
        # Шаг 1: Открываем главную страницу
        with allure.step(f"Открываем главную страницу {BASE_URL}"):
            main_page = MainPage(authorized_user)
            main_page.open_main_page()
            main_page.should_be_loaded()

        # Шаг 2: Находим элемент с ID тренера и кликаем
        with allure.step(f"Находим элемент с ID тренера {TRAINER_ID} и кликаем"):
            main_page.click_trainer_card()

        # Шаг 3: Проверяем, что перешли на страницу тренера
        with allure.step(f"Проверяем, что URL содержит {TRAINER_URL}"):
            main_page.wait_for_url_contains(TRAINER_URL)
            assert TRAINER_URL in main_page.get_current_url()

    # ========== ТЕСТ 2: Проверка активности ачивки ==========
    @allure.title("Проверка активности ачивки «Начало большого пути»")
    @allure.tag("TrainerPage")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.positive
    @pytest.mark.ui
    def test_beginning_achievement_is_active(self, authorized_user):
        """
        Шаги:
        1. Перейти на страницу тренера
        2. Найти ачивку «Начало большого пути»
        3. Проверить, что ачивка активна (имеет класс active)
        """
        # Шаг 1: Открываем страницу тренера
        with allure.step(f"Переходим на страницу тренера {TRAINER_URL}"):
            trainer_page = TrainerPage(authorized_user)
            trainer_page.open_trainer_page()
            trainer_page.should_be_loaded()

        # Шаг 2: Проверяем, что ачивка активна
        with allure.step("Проверяем, что ачивка «Начало большого пути» активна"):
            assert trainer_page.is_achievement_active(), "Ачивка не активна"

    # ========== ТЕСТ 3: Переход со страницы тренера на страницу Premium ==========
    @allure.title("Переход со страницы тренера на страницу покупки Премиума")
    @allure.tag("TrainerPage", "PremiumPage")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    @pytest.mark.ui
    def test_go_to_premium_from_trainer_page(self, authorized_user):
        """
        Шаги:
        1. Перейти на страницу тренера
        2. Найти блок Premium и кликнуть
        3. Проверить, что URL содержит PREMIUM_URL
        """
        # Шаг 1: Открываем страницу тренера
        with allure.step(f"Переходим на страницу тренера {TRAINER_URL}"):
            trainer_page = TrainerPage(authorized_user)
            trainer_page.open_trainer_page()
            trainer_page.should_be_loaded()

        # Шаг 2: Кликаем по блоку Premium
        with allure.step("Кликаем по блоку Premium"):
            trainer_page.click_premium_button()

        # Шаг 3: Проверяем, что перешли на страницу Premium
        with allure.step(f"Проверяем, что URL содержит {PREMIUM_URL}"):
            trainer_page.wait_for_url_contains(PREMIUM_URL)
            assert PREMIUM_URL in trainer_page.get_current_url()
