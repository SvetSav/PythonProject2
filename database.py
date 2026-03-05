from typing import List

import psycopg2
from psycopg2 import sql

from config import DB_CONFIG
from models import Employer, Vacancy


def create_database() -> None:
    """Создаёт базу данных, если она ещё не существует."""
    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database="postgres",  # подключаемся к стандартной БД, чтобы создать новую
    )
    conn.autocommit = True
    cur = conn.cursor()

    cur.execute(
        sql.SQL("SELECT 1 FROM pg_database WHERE datname = %s"), [DB_CONFIG["database"]]
    )
    exists = cur.fetchone()
    if not exists:
        cur.execute(
            sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_CONFIG["database"]))
        )
        print(f"База данных {DB_CONFIG['database']} создана.")
    else:
        print(f"База данных {DB_CONFIG['database']} уже существует.")

    cur.close()
    conn.close()


def create_tables() -> None:
    """Создаёт таблицы employers и vacancies."""
    commands = [
        """
        CREATE TABLE IF NOT EXISTS employers (
            id INTEGER PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            description TEXT,
            site_url VARCHAR(255),
            alternate_url VARCHAR(255)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS vacancies (
            id INTEGER PRIMARY KEY,
            employer_id INTEGER NOT NULL REFERENCES employers(id) ON DELETE CASCADE,
            title VARCHAR(255) NOT NULL,
            salary INTEGER,
            currency VARCHAR(10),
            url VARCHAR(255) NOT NULL,
            description TEXT,
            published_at TIMESTAMP
        )
        """,
    ]

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    for command in commands:
        cur.execute(command)
    conn.commit()
    cur.close()
    conn.close()
    print("Таблицы успешно созданы (или уже существовали).")


def insert_data(employers: List[Employer], vacancies: List[Vacancy]) -> None:
    """
    Заполняет таблицы данными.
    :param employers: список работодателей
    :param vacancies: список вакансий
    """
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Очищаем таблицы перед вставкой (для повторных запусков)
    cur.execute("TRUNCATE vacancies RESTART IDENTITY CASCADE")
    cur.execute("TRUNCATE employers RESTART IDENTITY CASCADE")

    # Вставка работодателей
    for emp in employers:
        cur.execute(
            """
            INSERT INTO employers (id, name, description, site_url, alternate_url)
            VALUES (%s, %s, %s, %s, %s)
        """,
            (emp.id, emp.name, emp.description, emp.site_url, emp.alternate_url),
        )

    # Вставка вакансий
    for vac in vacancies:
        cur.execute(
            """
            INSERT INTO vacancies (id, employer_id, title, salary, currency, url, description, published_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """,
            (
                vac.id,
                vac.employer_id,
                vac.title,
                vac.salary,
                vac.currency,
                vac.url,
                vac.description,
                vac.published_at,
            ),
        )

    conn.commit()
    cur.close()
    conn.close()
    print("Данные успешно загружены в БД.")
