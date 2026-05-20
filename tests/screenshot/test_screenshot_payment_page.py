# Сторонние библиотеки
import allure
import pytest
import time

# Локальные модули
from pages.premium_page import PremiumPage
from pages.payment_page import PaymentPage
from locators.payment_page_locators import PaymentPageLocators


@allure.suite("Скриншот-тесты страницы оплаты")
class TestScreenshotPaymentPage:

    @allure.title("Скриншот формы оплаты: {test_case}")
    @allure.tag("PaymentPage", "Screenshot")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.positive
    @pytest.mark.parametrize("test_case, fill_data, expected_name, expect_error, error_type", [
        (
            "пустая форма",
            None,
            "payment_form_empty.png",
            False,
            None
        ),
        (
            "заполненная форма (валидные данные)",
            {
                "card_number": "4111111111111111",
                "expiry": "12/28",
                "cvv": "125",
                "name": "IVAN IVANOV"
            },
            "payment_form_filled.png",
            False,
            None
        ),
        (
            "неверный номер карты",
            {"card_number": "1111111111111111"},
            "payment_form_invalid_card_number.png",
            True,
            "card_number"
        ),
        (
            "неверный срок карты",
            {"expiry": "1399"},
            "payment_form_invalid_expiry.png",
            True,
            "expiry"
        ),
    ])
    def test_payment_form_screenshot(self, authorized_user, screenshot_test, test_case, fill_data, expected_name,
                                     expect_error, error_type):
        # Шаг 1: Открываем страницу Premium
        with allure.step("Переходим на страницу Premium"):
            premium_page = PremiumPage(authorized_user)
            premium_page.open_premium_page()
            premium_page.should_be_loaded()

        # Шаг 2: Вводим количество дней
        with allure.step("Вводим количество дней (1)"):
            premium_page.enter_days(1)

        # Шаг 3: Нажимаем кнопку "Перейти к оплате"
        with allure.step("Нажимаем кнопку «Перейти к оплате»"):
            premium_page.click_buy_premium_button()

        # Шаг 4: Заполняем форму
        payment_page = PaymentPage(authorized_user)

        if fill_data:
            with allure.step(f"Заполняем форму: {test_case}"):
                is_valid_case = (test_case == "заполненная форма (валидные данные)")

                if "card_number" in fill_data:
                    if is_valid_case:
                        # Медленный посимвольный ввод (с пробелами) для стабильности (избегает мигания ошибок)
                        payment_page.fill_card_number_slow(fill_data["card_number"], delay=0.05)
                        # Ждём стабильного отсутствия ошибки номера карты
                        payment_page.wait_for_stable_no_errors(
                            PaymentPageLocators.card_number_error,
                            stable_duration=1.0,
                            timeout=10
                        )
                    else:
                        # Обычный ввод через send_keys (с пробелами)
                        payment_page.fill_card_number(fill_data["card_number"])
                if "expiry" in fill_data:
                    if is_valid_case:
                        # JS-вставка (вставка целиком) для стабильности (избегает мигания ошибок)
                        payment_page.fill_card_expiry_via_js(fill_data["expiry"])
                    else:
                        # Обычный ввод через send_keys (с пробелами)
                        payment_page.fill_card_expiry(fill_data["expiry"])
                if "cvv" in fill_data:
                    payment_page.fill_card_cvv(fill_data["cvv"])
                if "name" in fill_data:
                    payment_page.fill_card_name(fill_data["name"])

                # Дополнительный сброс фокуса для валидного кейса
                if is_valid_case:
                    # Снимаем фокус с текущего активного элемента (поля ввода)
                    authorized_user.execute_script("document.activeElement.blur()")

        # Шаг 5: Ожидаем стабильного состояния формы
        with allure.step("Ожидаем стабильного состояния формы"):
            if expect_error:
                # Небольшая задержка для стабилизации появляющихся ошибок
                time.sleep(0.5)
                if error_type == "card_number":
                    payment_page.wait_for_card_number_error_fully_visible()
                elif error_type == "expiry":
                    payment_page.wait_for_expiry_error_fully_visible()
            else:
                if test_case == "заполненная форма (валидные данные)":
                    payment_page.wait_for_submit_button_enabled()
                    # Небольшая задержка для визуального применения стилей кнопки
                    time.sleep(0.5)

        # Шаг 6: Делаем скриншот
        with allure.step(f"Делаем скриншот формы ({test_case})"):
            screenshot_test(
                driver=authorized_user,
                name=expected_name,
                element=PaymentPageLocators.payment_form_card,
            )
