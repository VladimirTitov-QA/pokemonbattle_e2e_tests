# Сторонние библиотеки
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """
    Базовый класс для всех Page Object.
    Содержит общие методы для работы с веб-элементами.
    """

    # URL конкретной страницы (переопределяется в дочерних классах)
    URL = None

    def __init__(self, driver, timeout: int = 5):
        """
        Инициализация BasePage.

        :param driver: экземпляр WebDriver
        :param timeout: таймаут для ожиданий (по умолчанию 5 секунд)
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        """Открывает указанный URL в браузере"""
        self.driver.get(url)

    def open_page(self):
        """
        Открывает страницу по URL, указанному в классе-наследнике.
        Используется, когда страница сама знает свой URL.
        """
        if not self.URL:
            raise Exception("self.URL is not set in the child class!")
        self.open(self.URL)

    def find(self, by_locator: tuple):
        """Находит один элемент на странице"""
        return self.wait.until(EC.presence_of_element_located(by_locator))

    def find_visible(self, by_locator: tuple):
        """Находит видимый элемент на странице"""
        return self.wait.until(EC.visibility_of_element_located(by_locator))

    def check_visible(self, by_locator: tuple):
        """Проверяет, что элемент видим на странице (с ассертом)"""
        target_element = self.wait.until(EC.visibility_of_element_located(by_locator))
        assert target_element.is_displayed(), f"Элемент по локатору {by_locator} не видим!"
        return target_element

    def click(self, by_locator: tuple):
        """Кликает по элементу"""
        elem = self.find(by_locator)
        elem.click()
        return elem

    def type(self, by_locator: tuple, text: str):
        """Вводит текст в поле ввода (посимвольно)"""
        elem = self.find(by_locator)
        elem.clear()
        elem.send_keys(text)
        return elem

    def type_via_js(self, by_locator: tuple, text: str, trigger_input: bool = True):
        """
        Вставляет текст в поле ввода через JavaScript (мгновенно)
        :param by_locator: локатор элемента
        :param text: текст для вставки
        :param trigger_input: вызывать ли событие 'input' после вставки (по умолчанию True)
        """
        elem = self.find(by_locator)
        elem.clear()  # очищаем поле на всякий случай
        self.driver.execute_script("arguments[0].value = arguments[1];", elem, text)
        if trigger_input:
            # Триггерим событие input, чтобы страница узнала об изменении
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', {bubbles: true}));", elem)
        return elem

    def get_current_url(self) -> str:
        """Возвращает текущий URL страницы"""
        return self.driver.current_url

    def wait_for_url_contains(self, text: str, timeout: int = 5):
        """Ожидает, что URL содержит указанный текст"""
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )
        return self