from typing import List, Tuple

import psycopg2

from config import DB_CONFIG


class DBManager:
    """Класс для выполнения запросов к базе данных о компаниях и вакансиях."""

    def __init__(self):
        self.conn = psycopg2.connect(**DB_CONFIG)
        self.cur = self.conn.cursor()

    def __del__(self):
        """Закрываем соединение при удалении объекта."""
        if hasattr(self, "cur") and self.cur:
            self.cur.close()
        if hasattr(self, "conn") and self.conn:
            self.conn.close()

    def get_companies_and_vacancies_count(self) -> List[Tuple[str, int]]:
        """
        Получает список всех компаний и количество вакансий у каждой.
        :return: список кортежей (название компании, количество вакансий)
        """
        query = """
            SELECT e.name, COUNT(v.id) AS vacancies_count
            FROM employers e
            LEFT JOIN vacancies v ON e.id = v.employer_id
            GROUP BY e.id, e.name
            ORDER BY vacancies_count DESC
        """
        self.cur.execute(query)
        return self.cur.fetchall()

    def get_all_vacancies(self) -> List[Tuple[str, str, int, str]]:
        """
        Получает список всех вакансий с указанием названия компании,
        названия вакансии, зарплаты и ссылки на вакансию.
        :return: список кортежей (компания, вакансия, зарплата, ссылка)
        """
        query = """
            SELECT e.name, v.title, v.salary, v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.id
            WHERE v.salary IS NOT NULL
            ORDER BY v.salary DESC
        """
        self.cur.execute(query)
        return self.cur.fetchall()

    def get_avg_salary(self) -> float:
        """
        Получает среднюю зарплату по вакансиям.
        :return: среднее значение salary (только не NULL)
        """
        query = "SELECT AVG(salary) FROM vacancies WHERE salary IS NOT NULL"
        self.cur.execute(query)
        result = self.cur.fetchone()[0]
        return float(result) if result else 0.0

    def get_vacancies_with_higher_salary(self) -> List[Tuple[str, str, int, str]]:
        """
        Получает список всех вакансий, у которых зарплата выше средней.
        :return: список кортежей (компания, вакансия, зарплата, ссылка)
        """
        avg = self.get_avg_salary()
        query = """
            SELECT e.name, v.title, v.salary, v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.id
            WHERE v.salary > %s
            ORDER BY v.salary DESC
        """
        self.cur.execute(query, (avg,))
        return self.cur.fetchall()

    def get_vacancies_with_keyword(
        self, keyword: str
    ) -> List[Tuple[str, str, int, str]]:
        """
        Получает список всех вакансий, в названии которых содержится ключевое слово.
        :param keyword: ключевое слово для поиска
        :return: список кортежей (компания, вакансия, зарплата, ссылка)
        """
        query = """
            SELECT e.name, v.title, v.salary, v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.id
            WHERE v.title ILIKE %s
            ORDER BY v.salary DESC
        """
        self.cur.execute(query, (f"%{keyword}%",))
        return self.cur.fetchall()
