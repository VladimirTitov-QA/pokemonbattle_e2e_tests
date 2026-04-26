# Сторонние библиотеки
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Локальные модули
from config.api_config import BASE_URL, PREMIUM_URL, TRAINER_URL
from data.test_trainer_data import TRAINER_ID
from locators.pokemons_list_locators import PokemonsListLocators
from locators.trainer_page_locators import TrainerPageLocators


@allure.suite("UI тесты навигации")
class TestNavigation:

    # ========== ТЕСТ 1: Переход на страницу тренера с главной ==========
    @allure.title("Переход на страницу тренера с главной страницы")
    @pytest.mark.positive
    def test_go_to_trainer_page_from_main(self, authorized_user):
        """
        Шаги:
        1. Открыть главную страницу
        2. Найти элемент с ID тренера в шапке и кликнуть
        3. Проверить, что URL изменился на TRAINER_URL
        """
        # Шаг 1: Открываем главную страницу
        with allure.step(f"Открываем главную страницу {BASE_URL}"):
            authorized_user.get(BASE_URL)

        # Шаг 2: Находим элемент с ID тренера и кликаем
        with allure.step(f"Находим элемент с ID тренера {TRAINER_ID} и кликаем"):
            trainer_element = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(PokemonsListLocators.trainer_card_id)
            )
            trainer_element.click()

        # Шаг 3: Проверяем, что перешли на страницу тренера
        with allure.step(f"Проверяем, что URL содержит {TRAINER_URL}"):
            WebDriverWait(authorized_user, 10).until(
                EC.url_contains(TRAINER_URL)
            )
            assert TRAINER_URL in authorized_user.current_url

    # ========== ТЕСТ 2: Проверка активности ачивки ==========
    @allure.title("Проверка активности ачивки «Начало большого пути»")
    @pytest.mark.positive
    def test_beginning_achievement_is_active(self, authorized_user):
        """
        Шаги:
        1. Перейти на страницу тренера
        2. Найти ачивку «Начало большого пути»
        3. Проверить, что ачивка активна (имеет класс active)
        """
        # Шаг 1: Переходим на страницу тренера
        with allure.step(f"Переходим на страницу тренера {TRAINER_URL}"):
            authorized_user.get(TRAINER_URL)

        # Шаг 2: Ожидаем загрузки страницы тренера (ждем появления иконок ачивок)
        with allure.step("Ожидаем загрузки страницы тренера"):
            WebDriverWait(authorized_user, 10).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".achievements_icon"))
            )

        # Шаг 3: Находим ачивку "Начало большого пути" и проверяем, что она активна
        with allure.step("Находим ачивку «Начало большого пути» и проверяем, что она активна"):
            achievement = WebDriverWait(authorized_user, 10).until(
                EC.visibility_of_element_located(TrainerPageLocators.beginning_achievement)
            )
            # Ожидаем появления класса active у ачивки
            WebDriverWait(authorized_user, 10).until(
                lambda d: "active" in achievement.get_attribute("class")
            )
            classes = achievement.get_attribute("class")
            assert "active" in classes, f"Ачивка не активна. Классы элемента: {classes}"

    # ========== ТЕСТ 3: Переход со страницы тренера в раздел Premium ==========
    @allure.title("Переход со страницы тренера в раздел покупки Премиума")
    @pytest.mark.positive
    def test_go_to_premium_from_trainer_page(self, authorized_user):
        """
        Шаги:
        1. Перейти на страницу тренера
        2. Найти блок Premium и кликнуть
        3. Проверить, что URL содержит PREMIUM_URL
        """
        # Шаг 1: Переходим на страницу тренера
        with allure.step(f"Переходим на страницу тренера {TRAINER_URL}"):
            authorized_user.get(TRAINER_URL)

        # Шаг 2: Ожидаем загрузки страницы тренера (появление блока Premium)
        with allure.step("Ожидаем загрузки страницы тренера"):
            WebDriverWait(authorized_user, 10).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-qa='premium']"))
            )

        # Шаг 3: Кликаем по блоку Premium
        with allure.step("Кликаем по блоку Premium"):
            premium_button = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(TrainerPageLocators.premium_button)
            )
            premium_button.click()

        # Шаг 4: Проверяем, что перешли на страницу Premium
        with allure.step(f"Проверяем, что URL содержит {PREMIUM_URL}"):
            WebDriverWait(authorized_user, 10).until(
                EC.url_contains(PREMIUM_URL)
            )
            assert PREMIUM_URL in authorized_user.current_url