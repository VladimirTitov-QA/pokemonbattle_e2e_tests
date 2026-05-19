# Сторонние библиотеки
from selenium.webdriver.common.by import By


class PremiumPageLocators:
    """Локаторы для страницы Premium /premium"""

    # Поле ввода количества дней
    days_input = (By.CSS_SELECTOR, "input[name='day']")

    # Кнопка "Перейти к оплате"
    buy_premium_button = (By.ID, "buy-premium")

    # Кнопка отмены подписки
    cancel_premium_button = (By.ID, "cancel-premium")

    # Кнопка подтверждения отмены
    confirm_cancel_button = (By.ID, "cancel-go-premium")

    # Сообщение об отмене подписки
    cancel_message = (By.CSS_SELECTOR, ".k_page_cansel_ok_premium")

    # Сообщение об успешном подключении Premium (после покупки)
    success_message = (By.CSS_SELECTOR, ".k_active_premium .k_title_premium")

    # Вся карточка Premium (для скриншот-тестов)
    premium_card = (By.CSS_SELECTOR, ".login__content.profile.k_page_main_premium")

    # Стоимость за день (после скидки)
    price_per_day = (By.CSS_SELECTOR, ".k_skidka_premium")
