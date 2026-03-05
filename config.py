import os

from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

# ID компаний
EMPLOYER_IDS = [
    1740,  # Яндекс
    3529,  # Сбер
    78638,  # Т-Банк
    2180,  # Ozon
    15478,  # VK
    84585,  # Avito
    1455,  # HeadHunter
    64174,  # 2ГИС
    3776,  # МТС
    4181,  # Банк ВТБ (ПАО)
]
