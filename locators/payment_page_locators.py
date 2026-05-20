# Сторонние библиотеки
from selenium.webdriver.common.by import By


class PaymentPageLocators:
    """Локаторы для страниц оплаты /payment/0, /payment_3ds, /payment_success"""

    # ========== СТРАНИЦА ВВОДА ДАННЫХ КАРТЫ (/payment/0) ==========

    # Поле ввода номера карты
    card_number_input = (By.CSS_SELECTOR, ".card_number")
    card_number_error = (By.CSS_SELECTOR, ".card_number + .style_1_base_input_error")

    # Поле ввода срока действия
    card_expiry_input = (By.CSS_SELECTOR, ".card_date")
    card_expiry_error = (By.CSS_SELECTOR, ".card_date + .style_1_base_input_error")

    # Поле ввода CVV
    card_cvv_input = (By.CSS_SELECTOR, ".card_csv")
    card_cvv_error = (By.CSS_SELECTOR, ".card_csv + .style_1_base_input_error")

    # Поле ввода имени владельца
    card_name_input = (By.CSS_SELECTOR, ".card_name")
    card_name_error = (By.CSS_SELECTOR, ".card_name + .style_1_base_input_error")

    # Кнопка "Оплатить" (на странице ввода карты)
    submit_payment_button = (By.XPATH, "//div[@class='style_1_base_button_payment_body']")

    # Форма оплаты (для скриншота)
    payment_form_card = (By.CSS_SELECTOR, ".payment_form_card")

    # ========== СТРАНИЦА 3DS (ВВОД SMS) (/payment_3ds) ==========

    # Поле ввода SMS-кода
    sms_code_input = (By.CSS_SELECTOR, ".threeds_number")

    # Кнопка "Оплатить" (на странице 3DS)
    sms_confirm_button = (By.XPATH, "//div[@class='style_1_base_button_payment_body']/button")

    # ========== СТРАНИЦА УСПЕШНОЙ ОПЛАТЫ (/payment_success) ==========

    # Сообщение об успешной оплате
    success_message = (By.CSS_SELECTOR, ".payment_status_top_title")

    # Кнопка "Вернуться в магазин"
    back_to_shop_button = (By.CSS_SELECTOR, ".payment_status_back, .link_back")
