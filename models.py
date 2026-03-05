from dataclasses import dataclass
from typing import Optional


@dataclass
class Employer:
    """Модель работодателя."""

    id: int
    name: str
    description: Optional[str] = None
    site_url: Optional[str] = None
    alternate_url: Optional[str] = None


@dataclass
class Vacancy:
    """Модель вакансии."""

    id: int
    employer_id: int
    title: str
    salary: Optional[int]  # рассчитанная зарплата в рублях (или None)
    currency: Optional[str]  # оригинальная валюта
    url: str
    description: Optional[str] = None
    published_at: Optional[str] = None
