# Локальные модули
from data.test_trainer_data import TRAINER_ID

# Эндпоинты api.pokemonbattle
BASE_URL = "https://pokemonbattle.ru"
PREMIUM_URL = f"{BASE_URL}/premium"
TRAINER_URL = f"{BASE_URL}/trainer/{TRAINER_ID}"

# Эндпоинты lavka.pokemonbattle для подготовки окружения (покупка/отмена премиума)
LAVKA_URL = "https://lavka.pokemonbattle.ru"
PAYMENTS_URL = f"{LAVKA_URL}/payments"
CANCEL_PREMIUM_URL = f"{LAVKA_URL}/cancel_premium"
