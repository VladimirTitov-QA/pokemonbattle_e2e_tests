# PokemonBattleE2ETests

Тестовый проект для автоматизации UI-тестирования Pokemon Battle.

## Структура проекта
```
pokemonbattle_e2e_tests/
│
├── config/
│ └── api_config.py # URL-ы API эндпоинтов (Pokemon Battle и Lavka)
│
├── data/
│ └── test_trainer_data.py # Тестовые данные тренера (ID)
│
├── locators/
│ ├── login_page_locators.py # Локаторы страницы авторизации
│ ├── payment_page_locators.py # Локаторы страниц оплаты (/payment/0, /payment_3ds, /payment_success)
│ ├── pokemons_list_locators.py # Локаторы страницы списка покемонов
│ ├── premium_page_locators.py # Локаторы страницы Premium (/premium)
│ └── trainer_page_locators.py # Локаторы страницы тренера (/trainer/{id})
│
├── tests/
│ └── e2e/
│   ├── test_navigation.py # Тесты навигации (переходы, ачивка)
│   └── test_premium.py # Тесты Premium (покупка, отмена)
│
├── .env # Переменные окружения (токен, логин, пароль)
├── .gitignore # Исключения для Git
├── conftest.py # Фикстуры (браузер, авторизация, API для Premium)
├── pytest.ini # Настройки и маркеры pytest
└── requirements.txt # Зависимости проекта
```

## Пояснения
- **Маркер `positive`** позволяет запускать позитивные тесты группой.
- **Разделение на `config/`, `data/`, `locators/`** обеспечивает разделение ответственности.
- **Фикстура `authorized_user`** управляет авторизацией через UI (логин/пароль).
- **Фикстуры `disable_premium` / `enable_premium`** подготавливают окружение через API.
- **Локаторы** вынесены в отдельные файлы для переиспользования и лёгкой поддержки.
- **Явные ожидания (`WebDriverWait`)** используются вместо `time.sleep()` для стабильности тестов.

### E2E тесты
#### Навигация (`test_navigation.py`)
- **Тест 1** — переход на страницу тренера с главной страницы
- **Тест 2** — проверка активности ачивки «Начало большого пути»
- **Тест 3** — переход со страницы тренера в раздел покупки Премиума

#### Premium (`test_premium.py`)
- **Тест 4** — покупка Премиума (заполнение формы, ввод SMS-кода, проверка успеха)
- **Тест 5** — отмена Премиума

## Запуск тестов
```bash
# Запуск всех тестов
pytest tests/e2e/ -v -s

# Запуск тестов навигации
pytest tests/e2e/test_navigation.py -v -s

# Запуск тестов Premium
pytest tests/e2e/test_premium.py -v -s

# Запуск позитивных тестов
pytest -m positive -v -s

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
- Python 3.14+
- Установленные зависимости из `requirements.txt`
- Файл `.env` с переменными:
  - `TRAINER_TOKEN`
  - `LOGIN`
  - `PASSWORD`
- Браузер Chrome (для Selenium WebDriver)

#### Проект выполнен в рамках учебной программы по автоматизации тестирования UI

---
**В этом файле используется верстка [Markdown](https://www.markdownguide.org/basic-syntax/)**