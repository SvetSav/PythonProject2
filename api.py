from typing import Dict, List, Optional

import requests


class HeadHunterAPI:
    """Класс для взаимодействия с публичным API hh.ru."""

    BASE_URL = "https://api.hh.ru/"

    def get_employer(self, employer_id: int) -> Optional[Dict]:
        """
        Получает информацию о работодателе по его ID.
        :param employer_id: ID работодателя на hh.ru
        :return: словарь с данными или None при ошибке
        """
        url = f"{self.BASE_URL}employers/{employer_id}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        print(f"Ошибка получения работодателя {employer_id}: {response.status_code}")
        return None

    def get_vacancies(self, employer_id: int, per_page: int = 100) -> List[Dict]:
        """
        Получает список вакансий для указанного работодателя.
        :param employer_id: ID работодателя
        :param per_page: количество вакансий на странице (макс. 100)
        :return: список вакансий (словарей)
        """
        url = f"{self.BASE_URL}vacancies"
        params = {
            "employer_id": employer_id,
            "per_page": per_page,
            "only_with_salary": True,  # берём только вакансии с зарплатой
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            return data.get("items", [])
        print(
            f"Ошибка получения вакансий для работодателя {employer_id}: {response.status_code}"
        )
        return []
