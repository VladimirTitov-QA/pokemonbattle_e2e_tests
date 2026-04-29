# Стандартные библиотеки
import os
from http import HTTPStatus

# Сторонние библиотеки
import pytest
import requests
from dotenv import load_dotenv
from selenium.webdriver import Chrome

# Локальные модули
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.api_config import BASE_URL, PAYMENTS_URL, CANCEL_PREMIUM_URL


@pytest.fixture(scope="session")
def driver():
    """
    Фикстура браузера.
    Создает экземпляр ChromeDriver один раз на всю сессию тестов.
    Закрывает браузер после завершения всех тестов.
    """
    driver = Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="session", autouse=True)
def load_envs():
    """
    Фикстура загрузки переменных окружения из файла .env.
    autouse=True - выполняется автоматически для всех тестов.
    scope="session" - один раз на сессию.
    """
    load_dotenv()


@pytest.fixture(scope="session")
def authorized_user(driver):
    """
    Фикстура авторизованного драйвера.
    Выполняет вход на сайт с использованием логина и пароля из .env.

    Шаги:
    1. Открыть страницу авторизации
    2. Выполнить вход
    3. Дождаться загрузки главной страницы (появление карточки тренера)
    """
    # Шаг 1-2: Открываем страницу авторизации и выполняем вход
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login()

    # Шаг 3: Ожидаем загрузки главной страницы (появление карточки тренера)
    main_page = MainPage(driver)
    main_page.should_be_loaded()

    yield driver


# ==================== API ФИКСТУРЫ ДЛЯ PREMIUM ====================

@pytest.fixture(scope="session")
def trainer_token():
    """Возвращает токен тренера из .env"""
    return os.getenv("TRAINER_TOKEN")


@pytest.fixture(scope="session")
def lavka_session(trainer_token):
    """
    Фикстура для работы с API Lavka (магазин) через requests.Session.
    Используется для подготовки окружения (покупка/отмена премиума).
    """
    with requests.Session() as session:
        session.headers.update({"trainer_token": trainer_token})
        yield session


@pytest.fixture(scope="function")
def premium_purchase_payload():
    """
    Фикстура возвращает валидный payload для покупки Pokemon Premium.
    Используется для подготовки окружения перед UI-тестами.
    """
    return {
        "order_type": "premium",
        "details": {
            "card_number": "4111111111111111",
            "secure_code": "56456",
            "card_name": "IVAN IVANOV",
            "card_cvv": "125",
            "card_actual": "12/28",
            "days": 30
        }
    }


@pytest.fixture(scope="function")
def disable_premium(lavka_session):
    """
    Отключает Premium через API перед тестом.
    Если Premium уже отключен, API вернёт 400 — игнорируем.
    """
    response = lavka_session.post(CANCEL_PREMIUM_URL)
    if response.status_code == HTTPStatus.BAD_REQUEST:
        pass
    else:
        assert response.status_code == HTTPStatus.OK, \
            f"Ошибка отключения Premium: ожидался код 200, получен {response.status_code}"
    yield


@pytest.fixture(scope="function")
def enable_premium(lavka_session, premium_purchase_payload):
    """
    Включает Premium через API перед тестом.
    Если Premium уже активен (код 400), пропускаем ошибку.
    """
    response = lavka_session.post(PAYMENTS_URL, json=premium_purchase_payload)
    if response.status_code == HTTPStatus.BAD_REQUEST:
        pass
    else:
        assert response.status_code == HTTPStatus.OK, \
            f"Ошибка включения Premium: ожидался код 200, получен {response.status_code}"
    yield