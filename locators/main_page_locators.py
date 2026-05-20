# Сторонние библиотеки
from selenium.webdriver.common.by import By

# Локальные модули
from data.test_trainer_data import TRAINER_ID


class MainPageLocators:
    """Локаторы для главной страницы"""

    # Карточка тренера с ID
    trainer_card_id = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()='{TRAINER_ID}']")
