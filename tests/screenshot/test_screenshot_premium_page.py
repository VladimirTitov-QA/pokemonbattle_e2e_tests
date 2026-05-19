# Сторонние библиотеки
import allure
import pytest

# Локальные модули
from pages.premium_page import PremiumPage
from locators.premium_page_locators import PremiumPageLocators


@allure.suite("Скриншот-тесты страницы Premium")
class TestScreenshotPremiumPage:

    @allure.title("Скриншот карточки Premium для разных диапазонов дней")
    @allure.tag("PremiumPage", "Screenshot", "Price")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.positive
    @pytest.mark.parametrize("days, expected_name", [
        (1, "premium_card_1_day"),           # до 30 дней
        (30, "premium_card_30_days"),        # 30–180 дней
        (180, "premium_card_180_days"),      # 180–365 дней
        (400, "premium_card_400_days"),      # более 365 дней
    ])
    def test_premium_card_screenshot(self, authorized_user, screenshot_test, days, expected_name):
        """
        Шаги:
        1. Перейти на страницу Premium
        2. Ввести количество дней
        3. Ожидаем появления стоимости за день (анимация завершена)
        4. Сделать скриншот всей карточки Premium
        """
        # Шаг 1: Открываем страницу Premium
        with allure.step("Переходим на страницу Premium"):
            premium_page = PremiumPage(authorized_user)
            premium_page.open_premium_page()
            premium_page.should_be_loaded()

        # Шаг 2: Вводим количество дней
        with allure.step(f"Вводим количество дней ({days})"):
            premium_page.enter_days(days)

        # Шаг 3: Ожидаем появления стоимости за день (анимация завершена)
        with allure.step("Ожидаем появления стоимости за день"):
            premium_page.wait_discount_visible()

        # Шаг 4: Делаем скриншот всей карточки Premium
        with allure.step("Делаем скриншот карточки Premium"):
            screenshot_test(
                driver=authorized_user,
                name=f"{expected_name}.png",
                element=PremiumPageLocators.premium_card,
            )
