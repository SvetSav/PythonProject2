from config import EMPLOYER_IDS
from database import create_database, create_tables, insert_data
from db_manager import DBManager
from utils import (fetch_employers_and_vacancies, print_all_vacancies,
                   print_avg_salary, print_companies_and_vacancies_count)


def main():
    # 1. Создание БД и таблиц
    print("Шаг 1. Создание базы данных и таблиц...")
    create_database()
    create_tables()

    # 2. Получение данных с hh.ru
    print("\nШаг 2. Получение данных о компаниях и вакансиях с hh.ru...")
    employers, vacancies = fetch_employers_and_vacancies(EMPLOYER_IDS)

    # 3. Загрузка данных в БД
    print("\nШаг 3. Загрузка данных в БД...")
    insert_data(employers, vacancies)

    # 4. Работа с DBManager и пользовательский интерфейс
    print("\nШаг 4. Интерактивный режим. Выберите действие:\n")
    dbm = DBManager()

    while True:
        print("\nДоступные команды:")
        print("1 - Список компаний и количество вакансий")
        print("2 - Список всех вакансий")
        print("3 - Средняя зарплата")
        print("4 - Вакансии с зарплатой выше средней")
        print("5 - Поиск вакансий по ключевому слову")
        print("0 - Выход")

        choice = input("\nВведите номер команды: ").strip()

        if choice == "1":
            data = dbm.get_companies_and_vacancies_count()
            print_companies_and_vacancies_count(data)

        elif choice == "2":
            data = dbm.get_all_vacancies()
            print_all_vacancies(data)

        elif choice == "3":
            avg = dbm.get_avg_salary()
            print_avg_salary(avg)

        elif choice == "4":
            data = dbm.get_vacancies_with_higher_salary()
            if data:
                print("\n--- Вакансии с зарплатой выше средней ---")
                for company, title, salary, url in data:
                    print(f"{company}: {title} - {salary} руб.\n{url}\n")
            else:
                print("Нет вакансий с зарплатой выше средней.")

        elif choice == "5":
            keyword = input("Введите ключевое слово для поиска: ").strip()
            if keyword:
                data = dbm.get_vacancies_with_keyword(keyword)
                if data:
                    print(f"\n--- Вакансии, содержащие '{keyword}' ---")
                    for company, title, salary, url in data:
                        print(f"{company}: {title} - {salary} руб.\n{url}\n")
                else:
                    print("Ничего не найдено.")
            else:
                print("Ключевое слово не может быть пустым.")

        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод, попробуйте снова.")


if __name__ == "__main__":
    main()
