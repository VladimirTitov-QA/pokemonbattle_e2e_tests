# PokemonBattleE2ETests

Тестовый проект для автоматизации UI-тестирования Pokemon Battle с использованием Page Object Model.

## Структура проекта
```
pokemonbattle_e2e_tests/
│
├── config/
│ └── api_config.py  # URL-ы API эндпоинтов (Pokemon Battle и Lavka)
│
├── data/
│ └── test_trainer_data.py  # Тестовые данные тренера (ID)
│
├── locators/
│ ├── login_page_locators.py  # Локаторы страницы авторизации
│ ├── main_page_locators.py  # Локаторы главной страницы
│ ├── payment_page_locators.py  # Локаторы страниц оплаты (/payment/0, /payment_3ds, /payment_success)
│ ├── premium_page_locators.py  # Локаторы страницы Premium
│ └── trainer_page_locators.py  # Локаторы страницы тренера
│
├── pages/
│ ├── base_page.py  # Базовый класс для всех Page Object
│ ├── login_page.py  # Page Object страницы авторизации
│ ├── main_page.py  # Page Object главной страницы
│ ├── payment_page.py  # Page Object страниц оплаты (/payment/0, /payment_3ds, /payment_success)
│ ├── premium_page.py  # Page Object страницы Premium
│ └── trainer_page.py  # Page Object страницы тренера
│
├── tests/
│ ├── e2e/
│ │ ├── test_navigation.py  # Тесты навигации (переходы, ачивка)
│ │ └── test_premium.py  # Тесты Premium (покупка, отмена)
│ └── screenshot/
    │ └── snapshots/  # Эталонные скриншоты
│   ├── test_screenshot_payment_page.py  # Скриншот-тесты страниц оплаты
│   ├── test_screenshot_premium_page.py  # Скриншот-тесты страницы Premium
│   └── test_screenshot_trainer_page.py  # Скриншот-тесты страницы тренера
│
├── .env  # Переменные окружения (токен, логин, пароль)
├── .flake8  # Конфигурация flake8 (длина строки 120, ignore)
├── .gitignore  # Исключения для Git
├── .gitlab-ci.yml  # CI/CD пайплайн (линтеры, тесты, ручная джоба)
├── .pylintrc  # Конфигурация pylint (отключены шумные проверки)
├── conftest.py  # Фикстуры (браузер, авторизация, API, скриншоты)
├── pytest.ini  # Настройки и маркеры pytest
├── README.md  # Основной файл документации проекта
├── requirements.txt  # Зависимости проекта
└── ruff.toml  # Конфигурация ruff (длина строки 120, ignore)
```

## Пояснения
- **Page Object Model** — каждая страница представлена отдельным классом в папке `pages/`.
- **Локаторы** вынесены в отдельные файлы в папке `locators/` для переиспользования.
- **Маркеры `positive` / `negative`** позволяют запускать тесты группами без дублирования кода.
- **Маркер `ui`** используется для фильтрации тестов в CI (запускаются только тесты с этим маркером).
- **Фикстура `authorized_user`** управляет авторизацией через UI (логин/пароль из `.env`).
- **Фикстуры `disable_premium` / `enable_premium`** подготавливают окружение через API Lavka.
- **Явные ожидания (`WebDriverWait`)** используются вместо `time.sleep()` для стабильности тестов.
- **Стабилизация ввода для скриншот-тестов** — для полей с агрессивной валидацией применяются специализированные методы:
  * номер карты вводится посимвольно с небольшой задержкой (`fill_card_number_slow`), 
  что сохраняет пробелы и даёт время валидации на каждый символ;
  * срок действия карты вставляется мгновенно через JS (`fill_card_expiry_via_js`), чтобы избежать мигания ошибок.
- **Скриншот-тесты** используют фикстуру `screenshot_test` с поддержкой маскирования динамических элементов.
- **Allure-разметка** добавлена в тесты для формирования подробных отчётов.
- **Хук `pytest_collection_modifyitems`** в `conftest.py` перекодирует имена тестов для корректного отображения 
  русских символов в консоли.
- **CI/CD (GitLab CI)** — файл `.gitlab-ci.yml` содержит стадии:
  - `linters` – запуск `flake8`, `pylint`, `ruff` (разрешены ошибки, они не блокируют пайплайн).
  - `tests` – запуск API-тестов с маркером `ui` (`pytest -m ui`), генерация Allure‑отчёта.
  - `final` – ручная джоба `final_job` для фиксации завершения пайплайна.
  - **Артефакты:** `pylint-report.txt`, `allure-results`, `allure-report`.

### E2E тесты
#### Навигация (`test_navigation.py`)
- **ТЕСТ 1** — переход на страницу тренера с главной страницы
- **ТЕСТ 2** — проверка активности ачивки «Начало большого пути»
- **ТЕСТ 3** — переход со страницы тренера на страницу покупки Премиума

#### Premium (`test_premium.py`)
- **ТЕСТ 4** — покупка Премиума (заполнение формы, ввод SMS-кода, проверка успеха)
- **ТЕСТ 5** — отмена Премиума

### Скриншот-тесты
#### Форма оплаты (`test_screenshot_payment_page.py`)
- **Пустая форма** — скриншот без ввода
- **Заполненная форма (валидные данные)** — используется JS-вставка для стабильности
- **Неверный номер карты** — проверка появления ошибки
- **Неверный срок карты** — проверка появления ошибки

#### Premium карточка (`test_screenshot_premium_page.py`)
- Скриншоты для разных диапазонов дней (1, 30, 180, 400)

#### Карточка тренера (`test_screenshot_trainer_page.py`)
- Скриншот с маскированием динамических элементов (покеболы, уровень, ачивки)

## Запуск тестов
```bash
# Запуск всех тестов С ОБНОВЛЕНИЕМ ЭТАЛОНОВ (с --update-snapshots / при первом запуске или после изменений скриншот-тестов)
pytest tests/ -v -s --update-snapshots
# Запуск всех тестов БЕЗ ОБНОВЛЕНИЯ ЭТАЛОНОВ (без --update-snapshots / последующие запуски (сравнение скриншот-тестов))
pytest tests/ -v -s

# Запуск только e2e тестов
pytest tests/e2e/ -v -s
# Запуск тестов навигации
pytest tests/e2e/test_navigation.py -v -s
# Запуск тестов Premium
pytest tests/e2e/test_premium.py -v -s
# Запуск конкретного теста по имени (из файла):
# ========== ТЕСТ 1 ==========
pytest tests/e2e/test_navigation.py::TestNavigation::test_go_to_trainer_page_from_main -v -s
# ========== ТЕСТ 2 ==========
pytest tests/e2e/test_navigation.py::TestNavigation::test_beginning_achievement_is_active -v -s
# ========== ТЕСТ 3 ==========
pytest tests/e2e/test_navigation.py::TestNavigation::test_go_to_premium_from_trainer_page -v -s
# ========== ТЕСТ 4: Покупка Премиума ==========			
pytest tests/e2e/test_premium.py::TestPremium::test_buy_premium -v -s
# ========== ТЕСТ 5: Отмена Премиума ==========
pytest tests/e2e/test_premium.py::TestPremium::test_cancel_premium -v -s

# Запуск только скриншот-тестов С ОБНОВЛЕНИЕМ ЭТАЛОНОВ (с --update-snapshots / при первом запуске или после изменений):
pytest tests/screenshot/ -v -s --update-snapshots
pytest tests/screenshot/test_screenshot_payment_page.py -v -s --update-snapshots
pytest tests/screenshot/test_screenshot_payment_page.py::TestScreenshotPaymentPage::test_payment_form_screenshot -v -s --update-snapshots
pytest tests/screenshot/test_screenshot_premium_page.py::TestScreenshotPremiumPage::test_premium_card_screenshot -v -s --update-snapshots
pytest tests/screenshot/test_screenshot_trainer_page.py::TestScreenshotTrainerPage::test_trainer_card_screenshot -v -s --update-snapshots
# Запуск скриншот-тестов БЕЗ ОБНОВЛЕНИЯ ЭТАЛОНОВ (без --update-snapshots / последующие запуски (сравнение))
pytest tests/screenshot/ -v -s
pytest tests/screenshot/test_screenshot_payment_page.py -v -s
pytest tests/screenshot/test_screenshot_premium_page.py -v -s
pytest tests/screenshot/test_screenshot_trainer_page.py -v -s
# Запуск конкретного скриншот-теста по имени (из файла):
pytest tests/screenshot/test_screenshot_payment_page.py::TestScreenshotPaymentPage::test_payment_form_screenshot -v -s
pytest tests/screenshot/test_screenshot_premium_page.py::TestScreenshotPremiumPage::test_premium_card_screenshot -v -s
pytest tests/screenshot/test_screenshot_trainer_page.py::TestScreenshotTrainerPage::test_trainer_card_screenshot -v -s

# Запуск позитивных тестов (маркер positive)
pytest -m positive -v -s
# Запуск UI-тестов (маркер ui) – для работы CI
pytest -m ui -v -s
```

## Генерация Allure-отчёта
```bash
# Способ 1: Автоматически (с флагом --html-report)
pytest tests/e2e/ -v --html-report
allure open allure-report

# Способ 2: Вручную
pytest tests/e2e/ -v
allure generate allure-results -o allure-report --clean --single-file
allure open allure-report
```

## Требования
- Python 3.12+
- Установленные зависимости из `requirements.txt`
- Файл `.env` с переменными:
  - `TRAINER_TOKEN`
  - `LOGIN`
  - `PASSWORD`
- Браузер Chrome (для Selenium WebDriver)

#### Проект выполнен в рамках учебной программы по автоматизации тестирования UI

---
**В этом файле используется верстка [Markdown](https://www.markdownguide.org/basic-syntax/)**
