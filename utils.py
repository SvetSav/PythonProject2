from typing import List, Tuple

from api import HeadHunterAPI
from models import Employer, Vacancy


def fetch_employers_and_vacancies(
    employer_ids: List[int],
) -> Tuple[List[Employer], List[Vacancy]]:
    """
    Получает через API данные о работодателях и их вакансиях.
    Возвращает два списка: Employer и Vacancy.
    """
    api = HeadHunterAPI()
    employers = []
    vacancies = []

    for emp_id in employer_ids:
        emp_data = api.get_employer(emp_id)
        if not emp_data:
            continue

        # Создаём объект Employer
        employer = Employer(
            id=emp_data["id"],
            name=emp_data["name"],
            description=emp_data.get("description"),
            site_url=emp_data.get("site_url"),
            alternate_url=emp_data.get("alternate_url"),
        )
        employers.append(employer)

        # Получаем вакансии
        vacancies_data = api.get_vacancies(emp_id)
        for vac in vacancies_data:
            # Обработка зарплаты: берём среднее в рублях
            salary = None
            currency = None
            if vac.get("salary"):
                sal = vac["salary"]
                currency = sal.get("currency")
                if currency == "RUR":
                    from_s = sal.get("from")
                    to_s = sal.get("to")
                    if from_s and to_s:
                        salary = (from_s + to_s) // 2
                    elif from_s:
                        salary = from_s
                    elif to_s:
                        salary = to_s

            vacancy = Vacancy(
                id=vac["id"],
                employer_id=emp_id,
                title=vac["name"],
                salary=salary,
                currency=currency,
                url=vac["alternate_url"],
                description=vac.get("snippet", {}).get("responsibility"),
                published_at=vac.get("published_at"),
            )
            vacancies.append(vacancy)

    return employers, vacancies


def print_companies_and_vacancies_count(data: List[Tuple[str, int]]) -> None:
    """Выводит список компаний с количеством вакансий."""
    print("\n--- Компании и количество вакансий ---")
    for company, count in data:
        print(f"{company}: {count} вакансий")


def print_all_vacancies(data: List[Tuple[str, str, int, str]]) -> None:
    """Выводит все вакансии в читаемом виде."""
    print("\n--- Все вакансии с зарплатой ---")
    for company, title, salary, url in data:
        salary_str = f"{salary} руб." if salary else "не указана"
        print(
            f"Компания: {company}\nВакансия: {title}\nЗарплата: {salary_str}\nСсылка: {url}\n"
        )


def print_avg_salary(avg: float) -> None:
    """Выводит среднюю зарплату."""
    print(f"\n--- Средняя зарплата по всем вакансиям ---\n{avg:.2f} руб.\n")
