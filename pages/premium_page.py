# Локальные модули
from config.api_config import PREMIUM_URL
from pages.base_page import BasePage
from locators.premium_page_locators import PremiumPageLocators


class PremiumPage(BasePage):
    """Page Object для страницы Premium /premium"""

    # URL страницы Premium
    URL = PREMIUM_URL

    def __init__(self, driver):
        super().__init__(driver)

    def open_premium_page(self):
        """Открывает страницу Premium"""
        self.open_page()

    def should_be_loaded(self):
        """
        Проверяет, что страница Premium загружена (до покупки).
        Поле ввода дней видимо.
        """
        self.check_visible(PremiumPageLocators.days_input)

    def should_be_loaded_cancel(self):
        """
        Проверяет, что страница Premium для отмены загружена (после покупки).
        Кнопка отмены подписки видима.
        """
        self.check_visible(PremiumPageLocators.cancel_premium_button)

    def enter_days(self, days: int):
        """Вводит количество дней"""
        self.type(PremiumPageLocators.days_input, str(days))

    def click_buy_premium_button(self):
        """Кликает по кнопке «Перейти к оплате»"""
        self.click(PremiumPageLocators.buy_premium_button)

    def click_cancel_premium_button(self):
        """Кликает по кнопке «Отменить подписку»"""
        self.click(PremiumPageLocators.cancel_premium_button)

    def click_confirm_cancel_button(self):
        """Кликает по кнопке подтверждения отмены"""
        self.click(PremiumPageLocators.confirm_cancel_button)

    def is_cancel_message_displayed(self) -> bool:
        """Проверяет, отображается ли сообщение об отмене подписки"""
        try:
            self.find_visible(PremiumPageLocators.cancel_message)
            return True
        except Exception:
            return False

    def get_success_message_text(self) -> str:
        """Возвращает текст сообщения об успешном подключении Premium"""
        element = self.find_visible(PremiumPageLocators.success_message)
        return element.text

    def wait_discount_visible(self):
        """
        Ожидает, что элемент скидки (стоимость за день) полностью видим.
        Проверяет, что атрибут style пустой (анимация завершена).
        """
        self.wait.until(
            lambda d: d.find_element(*PremiumPageLocators.price_per_day).get_attribute("style").strip() == ""
        )
