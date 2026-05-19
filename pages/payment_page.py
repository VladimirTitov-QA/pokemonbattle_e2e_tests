# Сторонние библиотеки
from selenium.webdriver.support import expected_conditions as EC

# Локальные модули
from pages.base_page import BasePage
from locators.payment_page_locators import PaymentPageLocators


class PaymentPage(BasePage):
    """Page Object для страниц оплаты /payment/0, /payment_3ds, /payment_success"""

    def __init__(self, driver):
        super().__init__(driver)

    # ========== СТРАНИЦА ВВОДА ДАННЫХ КАРТЫ (/payment/0) ==========

    def fill_card_number(self, card_number: str):
        """Заполняет номер карты (посимвольно) через send_keys"""
        self.type(PaymentPageLocators.card_number_input, card_number)

    def fill_card_number_slow(self, card_number: str, delay: float = 0.1):
        """Заполняет номер карты (посимвольно с задержкой, для стабильности валидации)"""
        self.type_with_delay(PaymentPageLocators.card_number_input, card_number, delay)

    def fill_card_expiry(self, expiry: str):
        """Заполняет срок действия карты (посимвольно) через send_keys"""
        self.type(PaymentPageLocators.card_expiry_input, expiry)

    def fill_card_expiry_via_js(self, expiry: str):
        """Заполняет срок действия карты через JS (вставка целиком, для стабильности валидации)"""
        self.type_via_js(PaymentPageLocators.card_expiry_input, expiry)

    def fill_card_cvv(self, cvv: str):
        """Заполняет CVV код (посимвольно) через send_keys"""
        self.type(PaymentPageLocators.card_cvv_input, cvv)

    def fill_card_name(self, name: str):
        """Заполняет имя владельца карты (посимвольно) через send_keys"""
        self.type(PaymentPageLocators.card_name_input, name)

    def click_submit_payment_button(self):
        """Кликает по кнопке «Оплатить» на странице ввода карты"""
        self.click(PaymentPageLocators.submit_payment_button)

    def wait_for_card_number_error_disappear(self, timeout: int = 5):
        """Ожидает исчезновения ошибки номера карты"""
        self.wait.until(EC.invisibility_of_element_located(PaymentPageLocators.card_number_error))

    def wait_for_expiry_error_disappear(self, timeout: int = 5):
        """Ожидает исчезновения ошибки срока действия"""
        self.wait.until(EC.invisibility_of_element_located(PaymentPageLocators.card_expiry_error))

    def wait_for_cvv_error_disappear(self, timeout: int = 5):
        """Ожидает исчезновения ошибки CVV"""
        self.wait.until(EC.invisibility_of_element_located(PaymentPageLocators.card_cvv_error))

    def wait_for_name_error_disappear(self, timeout: int = 5):
        """Ожидает исчезновения ошибки имени владельца"""
        self.wait.until(EC.invisibility_of_element_located(PaymentPageLocators.card_name_error))

    def wait_for_card_number_error_fully_visible(self, timeout: int = 10):
        """Ожидает, что ошибка номера карты полностью видима"""
        self.wait.until(EC.visibility_of_element_located(PaymentPageLocators.card_number_error))

    def wait_for_expiry_error_fully_visible(self, timeout: int = 10):
        """Ожидает, что ошибка срока карты полностью видима"""
        self.wait.until(EC.visibility_of_element_located(PaymentPageLocators.card_expiry_error))

    def wait_for_submit_button_enabled(self, timeout: int = 10):
        """Ожидает, что кнопка Оплатить стала активной (без класса disable)"""
        self.wait.until(
            lambda driver: "disable" not in
            driver.find_element(*PaymentPageLocators.submit_payment_button).get_attribute("class")
        )

    # ========== СТРАНИЦА 3DS (ВВОД SMS) (/payment_3ds) ==========

    def fill_sms_code(self, code: str):
        """Вводит SMS-код на странице 3DS (посимвольно) через send_keys"""
        self.type(PaymentPageLocators.sms_code_input, code)

    def click_sms_confirm_button(self):
        """Кликает по кнопке «Оплатить» на странице 3DS"""
        self.click(PaymentPageLocators.sms_confirm_button)

    # ========== СТРАНИЦА УСПЕШНОЙ ОПЛАТЫ (/payment_success) ==========

    def is_success_message_displayed(self) -> bool:
        """Проверяет, отображается ли сообщение об успешной оплате"""
        try:
            self.find_visible(PaymentPageLocators.success_message)
            return True
        except Exception:
            return False

    def click_back_to_shop_button(self):
        """Кликает по кнопке «Вернуться в магазин»"""
        self.click(PaymentPageLocators.back_to_shop_button)
