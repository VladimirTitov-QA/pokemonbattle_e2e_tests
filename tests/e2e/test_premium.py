# Сторонние библиотеки
import allure
import pytest

# Локальные модули
from pages.premium_page import PremiumPage
from pages.payment_page import PaymentPage


@allure.suite("UI тесты Premium")
class TestPremium:

    # ========== ТЕСТ 4: Покупка Премиума ==========
    @allure.title("Покупка Премиума")
    @allure.tag("PremiumPage", "PaymentPage")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    def test_buy_premium(self, authorized_user, disable_premium, premium_purchase_payload):
        """
        Шаги:
        1. Перейти на страницу /premium
        2. Ввести количество дней (1)
        3. Нажать кнопку "Перейти к оплате"
        4. Заполнить данные тестовой карты
        5. Нажать кнопку "Оплатить"
        6. Ввести SMS-код на странице 3DS
        7. Нажать кнопку "Оплатить" на странице 3DS
        8. Проверить сообщение об успешной оплате
        9. Кликнуть "Вернуться в магазин"
        10. Проверить сообщение "Премиум успешно подключен!"
        """
        # Шаг 1: Переходим на страницу Premium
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

        # Шаг 4: Заполняем данные тестовой карты на странице оплаты
        with allure.step("Заполняем данные тестовой карты"):
            payment_page = PaymentPage(authorized_user)
            card_data = premium_purchase_payload["details"]

            # Номер карты
            payment_page.fill_card_number(card_data["card_number"])
            payment_page.wait_for_card_number_error_disappear()

            # Срок действия
            payment_page.fill_card_expiry(card_data["card_actual"])
            payment_page.wait_for_expiry_error_disappear()

            # CVV
            payment_page.fill_card_cvv(card_data["card_cvv"])
            payment_page.wait_for_cvv_error_disappear()

            # Имя владельца
            payment_page.fill_card_name(card_data["card_name"])
            payment_page.wait_for_name_error_disappear()

        # Шаг 5: Нажимаем кнопку «Оплатить»
        with allure.step("Нажимаем кнопку «Оплатить»"):
            payment_page.click_submit_payment_button()

        # Шаг 6: Вводим SMS-код на странице 3DS
        with allure.step(f"Вводим SMS-код: {premium_purchase_payload['details']['secure_code']}"):
            payment_page.fill_sms_code(premium_purchase_payload["details"]["secure_code"])

        # Шаг 7: Нажимаем кнопку «Оплатить» на странице 3DS
        with allure.step("Нажимаем кнопку «Оплатить» на странице 3DS"):
            payment_page.click_sms_confirm_button()

        # Шаг 8: Проверяем успешность оплаты
        with allure.step("Проверяем, что оплата прошла успешно"):
            assert payment_page.is_success_message_displayed(), "Сообщение об успешной оплате не появилось"

        # Шаг 9: Кликаем "Вернуться в магазин"
        with allure.step("Переходим на страницу Premium через кнопку «Вернуться в магазин»"):
            payment_page.click_back_to_shop_button()

        # Шаг 10: Проверяем сообщение "Премиум успешно подключен!"
        with allure.step("Проверяем сообщение «Премиум успешно подключен!»"):
            assert "Премиум успешно подключен" in premium_page.get_success_message_text(), \
                "Сообщение 'Премиум успешно подключен!' не появилось"

    # ========== ТЕСТ 5: Отмена Премиума ==========
    @allure.title("Отмена Премиума")
    @allure.tag("PremiumPage")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    def test_cancel_premium(self, authorized_user, enable_premium):
        """
        Шаги:
        1. Перейти на страницу /premium
        2. Нажать кнопку "Отменить подписку"
        3. Подтвердить отмену
        4. Проверить, что подписка отменена
        """
        # Шаг 1: Переходим на страницу Premium
        with allure.step("Переходим на страницу Premium"):
            premium_page = PremiumPage(authorized_user)
            premium_page.open_premium_page()
            premium_page.should_be_loaded_cancel()

        # Шаг 2: Нажимаем кнопку "Отменить подписку"
        with allure.step("Нажимаем кнопку «Отменить подписку»"):
            premium_page.click_cancel_premium_button()

        # Шаг 3: Подтверждаем отмену
        with allure.step("Подтверждаем отмену подписки"):
            premium_page.click_confirm_cancel_button()

        # Шаг 4: Проверяем, что подписка отменена
        with allure.step("Проверяем, что подписка отменена"):
            assert premium_page.is_cancel_message_displayed(), "Сообщение об отмене подписки не появилось"
