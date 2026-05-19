# Сторонние библиотеки
from selenium.webdriver.common.by import By


class TrainerPageLocators:
    """Локаторы для страницы тренера /trainer/{id}"""

    # Кнопка/блок перехода в раздел Premium
    premium_button = (By.CSS_SELECTOR, "[data-qa='premium']")

    # Ачивка "Начало большого пути"
    beginning_achievement = (By.CSS_SELECTOR, ".achievements_icon.beginning-icon")

    # Карточка характеристик тренера (вся)
    trainer_card = (By.CSS_SELECTOR, ".single_page_body_content_inner_top_list_attr")

    # Количество покеболов (меняется часто)
    pokeballs_count = (By.XPATH, "//span[contains(text(), 'Покеболы')]/following-sibling::span")

    # Полоска прогресса покеболов (меняется часто)
    pokeballs_slides = (By.XPATH, "//span[contains(text(), 'Покеболы')]/following-sibling::ul")

    # Уровень тренера (меняется часто)
    trainer_level = (By.XPATH, "//span[contains(text(), 'Уровень')]/following-sibling::span")

    # Полоска прогресса уровня (меняется часто)
    level_slides = (By.XPATH, "//span[contains(text(), 'Уровень')]/following-sibling::ul")

    # Иконки ачивок (меняется часто)
    achievements_icons = (By.CSS_SELECTOR, ".achievements_icon")
