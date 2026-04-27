# Стандартные библиотеки
import os
from http import HTTPStatus

# Сторонние библиотеки
import pytest
import requests
from dotenv import load_dotenv
from selenium.webdriver import Chrome
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Локальные модули
from locators.login_page_locators import LoginPageLocators
from locators.pokemons_list_locators import PokemonsListLocators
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
    # Неявное ожидание (5 секунд) — действует для всех find_element
    driver.implicitly_wait(5)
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
    1. Открыть главную страницу
    2. Ввести логин
    3. Ввести пароль
    4. Нажать кнопку входа
    5. Дождаться загрузки главной страницы (появление ID тренера)
    """
    # Шаг 1: Открываем главную страницу
    driver.get(BASE_URL)

    # Шаг 2: Находим поле ввода логина и вводим логин
    login_input = driver.find_element(*LoginPageLocators.login_input)
    login_input.send_keys(os.getenv("LOGIN"))

    # Шаг 3: Находим поле ввода пароля и вводим пароль
    password_input = driver.find_element(*LoginPageLocators.password_input)
    password_input.send_keys(os.getenv("PASSWORD"))

    # Шаг 4: Находим кнопку входа и нажимаем
    login_button = driver.find_element(*LoginPageLocators.login_button)
    login_button.click()

    # Шаг 5: Ожидаем загрузки главной страницы (появление ID тренера)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located(PokemonsListLocators.trainer_card_id))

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
    Используется для подготовки окружения перед тестом покупки Premium.
    Если Premium уже отключен, API вернёт 400 — игнорируем.
    """
    response = lavka_session.post(CANCEL_PREMIUM_URL)
    # 200 - успешно отключили, 400 - уже был отключен
    if response.status_code == HTTPStatus.BAD_REQUEST:
        pass  # Уже отключен, ничего страшного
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
    # 200 - успешно включили, 400 - уже был включен
    if response.status_code == HTTPStatus.BAD_REQUEST:
        pass  # Уже активен, ничего страшного
    else:
        assert response.status_code == HTTPStatus.OK, \
            f"Ошибка включения Premium: ожидался код 200, получен {response.status_code}"
    yield