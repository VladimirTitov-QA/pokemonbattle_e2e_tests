# Сторонние библиотеки
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Локальные модули
from config.api_config import PREMIUM_URL
from locators.premium_page_locators import PremiumPageLocators
from locators.payment_page_locators import PaymentPageLocators


@allure.suite("UI тесты Premium")
class TestPremium:

    # ========== ТЕСТ 4: Покупка Премиума ==========
    @allure.title("Покупка Премиума")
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
        11. Обновить страницу
        """
        # Шаг 1: Переходим на страницу Premium
        with allure.step(f"Переходим на страницу {PREMIUM_URL}"):
            authorized_user.get(PREMIUM_URL)

        # Шаг 2: Вводим количество дней
        with allure.step("Вводим количество дней (1)"):
            days_input = WebDriverWait(authorized_user, 10).until(
                EC.presence_of_element_located(PremiumPageLocators.days_input)
            )
            days_input.clear()
            days_input.send_keys("1")

        # Шаг 3: Нажимаем кнопку "Перейти к оплате"
        with allure.step("Нажимаем кнопку «Перейти к оплате»"):
            buy_button = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(PremiumPageLocators.buy_premium_button)
            )
            buy_button.click()

        # Шаг 4: Заполняем данные тестовой карты на странице оплаты
        with allure.step("Заполняем данные тестовой карты"):
            card_data = premium_purchase_payload["details"]

            # Номер карты
            card_number = WebDriverWait(authorized_user, 10).until(
                EC.presence_of_element_located(PaymentPageLocators.card_number_input)
            )
            card_number.clear()
            card_number.send_keys(card_data["card_number"])
            # Ожидаем, что ошибка номера карты исчезнет
            WebDriverWait(authorized_user, 5).until(
                EC.invisibility_of_element_located(PaymentPageLocators.card_number_error)
            )

            # Срок действия
            expiry_input = WebDriverWait(authorized_user, 10).until(
                EC.presence_of_element_located(PaymentPageLocators.card_expiry_input)
            )
            expiry_input.clear()
            expiry_input.send_keys(card_data["card_actual"])
            # Ожидаем, что ошибка срока исчезнет
            WebDriverWait(authorized_user, 5).until(
                EC.invisibility_of_element_located(PaymentPageLocators.card_expiry_error)
            )

            # CVV
            cvv_input = WebDriverWait(authorized_user, 10).until(
                EC.presence_of_element_located(PaymentPageLocators.card_cvv_input)
            )
            cvv_input.clear()
            cvv_input.send_keys("125")
            # Ожидаем, что ошибка CVV исчезнет
            WebDriverWait(authorized_user, 5).until(
                EC.invisibility_of_element_located(PaymentPageLocators.card_cvv_error)
            )

            # Имя владельца
            name_input = WebDriverWait(authorized_user, 10).until(
                EC.presence_of_element_located(PaymentPageLocators.card_name_input)
            )
            name_input.clear()
            name_input.send_keys(card_data["card_name"])
            # Ожидаем, что ошибка имени исчезнет
            WebDriverWait(authorized_user, 5).until(
                EC.invisibility_of_element_located(PaymentPageLocators.card_name_error)
            )

        # Шаг 5: Нажимаем кнопку «Оплатить»
        with allure.step("Нажимаем кнопку «Оплатить»"):
            submit_button = WebDriverWait(authorized_user, 15).until(
                EC.element_to_be_clickable(PaymentPageLocators.submit_payment_button)
            )
            submit_button.click()

        # Шаг 6: Вводим SMS-код на странице 3DS
        with allure.step(f"Вводим SMS-код: {premium_purchase_payload['details']['secure_code']}"):
            sms_input = WebDriverWait(authorized_user, 15).until(
                EC.presence_of_element_located(PaymentPageLocators.sms_code_input)
            )
            sms_input.send_keys(premium_purchase_payload["details"]["secure_code"])

        # Шаг 7: Нажимаем кнопку «Оплатить» на странице 3DS
        with allure.step("Нажимаем кнопку «Оплатить» на странице 3DS"):
            confirm_button = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(PaymentPageLocators.sms_confirm_button)
            )
            confirm_button.click()

        # Шаг 8: Проверяем успешность оплаты
        with allure.step("Проверяем, что оплата прошла успешно"):
            success = WebDriverWait(authorized_user, 15).until(
                EC.visibility_of_element_located(PaymentPageLocators.success_message)
            )
            assert success.is_displayed(), "Сообщение об успешной оплате не появилось"

        # Шаг 9: Кликаем "Вернуться в магазин"
        with allure.step("Переходим на страницу Premium через кнопку «Вернуться в магазин»"):
            back_button = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(PaymentPageLocators.back_to_shop_button)
            )
            back_button.click()

        # Шаг 10: Проверяем сообщение "Премиум успешно подключен!"
        with allure.step("Проверяем сообщение «Премиум успешно подключен!»"):
            premium_success_message = WebDriverWait(authorized_user, 15).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".k_active_premium .k_title_premium"))
            )
            assert "Премиум успешно подключен" in premium_success_message.text, \
                f"Ожидалось 'Премиум успешно подключен', получено '{premium_success_message.text}'"

    # ========== ТЕСТ 5: Отмена Премиума ==========
    @allure.title("Отмена Премиума")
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
        with allure.step(f"Переходим на страницу {PREMIUM_URL}"):
            authorized_user.get(PREMIUM_URL)

        # Шаг 2: Нажимаем кнопку "Отменить подписку"
        with allure.step("Нажимаем кнопку «Отменить подписку»"):
            cancel_button = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(PremiumPageLocators.cancel_premium_button)
            )
            cancel_button.click()

        # Шаг 3: Подтверждаем отмену
        with allure.step("Подтверждаем отмену подписки"):
            confirm_button = WebDriverWait(authorized_user, 10).until(
                EC.element_to_be_clickable(PremiumPageLocators.confirm_cancel_button)
            )
            confirm_button.click()

        # Шаг 4: Проверяем, что подписка отменена
        with allure.step("Проверяем, что подписка отменена"):
            cancel_message = WebDriverWait(authorized_user, 15).until(
                EC.visibility_of_element_located(PremiumPageLocators.cancel_message)
            )
            assert cancel_message.is_displayed(), "Сообщение об отмене подписки не появилось"