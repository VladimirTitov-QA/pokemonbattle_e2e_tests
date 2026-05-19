# Стандартные библиотеки
import io
import os
import sys
from http import HTTPStatus
from pathlib import Path

# Сторонние библиотеки
import pytest
import requests
from dotenv import load_dotenv
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
from PIL import Image, ImageChops

# Локальные модули
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.api_config import PAYMENTS_URL, CANCEL_PREMIUM_URL


# ==================== БАЗОВЫЕ ФИКСТУРЫ ====================

@pytest.fixture(scope="session")
def driver():
    """
    Фикстура браузера.
    В CI (GitLab) запускается в headless-режиме с фиксированным размером окна.
    Локально запускается обычный Chrome с максимизацией окна.
    Создает экземпляр ChromeDriver один раз на всю сессию тестов.
    Закрывает браузер после завершения всех тестов.
    """
    chrome_options = Options()

    # Определяем, запущены ли мы в GitLab CI
    if os.getenv("CI"):
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        driver = Chrome(options=chrome_options)

    # Локальный запуск (не CI): обычный браузер с максимизацией окна
    else:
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


# ==================== ФИКСТУРЫ ДЛЯ СКРИНШОТ-ТЕСТОВ ====================

def hide_element(driver, locator):
    """
    Скрывает элемент, делая его прозрачным (opacity=0).
    Используется для маскирования динамических элементов в скриншот-тестах.
    """
    if hasattr(locator, "get_attribute"):
        elems = [locator]
    elif isinstance(locator, tuple):
        elems = driver.find_elements(*locator)
    else:
        raise Exception("Некорректный элемент/локатор!")

    for el in elems:
        driver.execute_script(
            "arguments[0].style.transition='none';"
            "arguments[0].style.opacity='0';", el
        )


@pytest.fixture(scope="function")
def screenshot_test(assert_snapshot, request, browser_name):
    """
    Фикстура для создания и сравнения скриншотов.
    Поддерживает:
    - скриншот всей страницы
    - скриншот конкретного элемента
    - маскирование динамических элементов (mask)

    При первом запуске необходимо использовать флаг --update-snapshots
    """

    # Шаг: Определяем внутреннюю функцию для выполнения скриншот-сравнения
    # Выполняет скриншот-сравнение с учётом маскирования элементов
    def run(
            driver,
            name: str,
            element=None,
            threshold: float = 0.05,
            baseline_dir: str = str(Path(request.node.fspath).parent / "__snapshots__" / browser_name / sys.platform),
            diff_dir: str = str(Path(request.node.fspath).parent / "__screenshot_diffs__"),
            mask: list = None
    ):

        # Шаг 1: Маскируем динамические элементы
        if mask:
            for loc in mask:
                try:
                    hide_element(driver, loc)
                except Exception:
                    pass

        # Шаг 2: Делаем скриншот страницы или элемента
        if element is None:  # снимок всей страницы, если элемент не указан
            png = driver.get_screenshot_as_png()
        else:
            if isinstance(element, tuple):  # поиск элемента, если указан локатор для него
                element = driver.find_element(*element)
            png = element.screenshot_as_png  # работа с WebElement напрямую, если передаём уже найденный элемент

        # Шаг 3: Сравниваем с эталоном
        try:
            assert_snapshot(png, name=name, threshold=threshold)
            return
        except (AssertionError, ValueError):
            # AssertionError для отличия скриншотов, ValueError для отличия размеров элементов

            # Шаг 4: При ошибке сохраняем actual, baseline и diff для отладки
            if not os.path.isdir(diff_dir):
                os.mkdir(diff_dir)

            baseline_path = os.path.join(baseline_dir, name)

            if name.lower().endswith(".png"):
                name = name[:-4]

            actual_path = os.path.join(diff_dir, f"{name}_actual.png")
            base_copy = os.path.join(diff_dir, f"{name}_baseline.png")
            diff_path = os.path.join(diff_dir, f"{name}_diff.png")

            actual = Image.open(io.BytesIO(png)).convert("RGBA")
            baseline = Image.open(baseline_path).convert("RGBA")

            actual.save(actual_path)
            baseline.save(base_copy)

            # Приводим к одному размеру, если нужно
            if actual.size != baseline.size:
                w = min(actual.width, baseline.width)
                h = min(actual.height, baseline.height)
                actual = actual.crop((0, 0, w, h))
                baseline = baseline.crop((0, 0, w, h))

            # Подсвечиваем различия красным
            diff = ImageChops.difference(baseline, actual)
            mask_img = diff.convert("L").point(lambda v: 255 if v > 10 else 0, mode="1")
            red = Image.new("RGB", actual.size, (255, 0, 0))
            highlight = actual.convert("RGB").copy()
            highlight.paste(red, mask=mask_img)

            highlight.save(diff_path)
            pytest.fail(
                f"Snapshot mismatch for '{name}'. "
                f"See {actual_path}, {base_copy}, {diff_path}"
            )

    return run


# ==================== ХУК-ФУНКЦИЯ ДЛЯ ЧИТАЕМОГО ВЫВОДА В КОНСОЛИ ====================

def pytest_collection_modifyitems(items):
    """
    Перекодирует имена тестов для корректного отображения русских символов в консоли.
    Преобразует экранированные последовательности вида \\u0432\\u0438\\u0434 обратно в читаемый текст.
    """
    for item in items:
        # Раскодируем имя теста
        item.name = item.name.encode("utf-8").decode("unicode_escape")
        # Раскодируем полный идентификатор теста (путь + имя)
        item._nodeid = item.nodeid.encode("utf-8").decode("unicode_escape")
