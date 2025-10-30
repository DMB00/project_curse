import pytest
import json
from datetime import datetime
from src.services import (
    profitable_cashback_categories,
    investment_bank,
    simple_search,
    search_by_phone_numbers,
    search_person_transfers
)


class TestServices:
    """Тесты для сервисов."""

    @pytest.fixture
    def sample_transactions(self):
        """Фикстура с тестовыми транзакциями."""
        return [
            {
                "Дата операции": "2024-01-10",
                "Сумма операции": 1000.0,
                "Категория": "Супермаркеты",
                "Описание": "Покупка в Лента"
            },
            {
                "Дата операции": "2024-01-11",
                "Сумма операции": 500.0,
                "Категория": "Рестораны",
                "Описание": "Ужин в ресторане"
            }
        ]

    def test_profitable_cashback_categories(self, sample_transactions):
        """Тест анализа выгодных категорий кешбэка."""
        result = profitable_cashback_categories(sample_transactions, 2024, 1)
        assert isinstance(result, dict)
        assert len(result) > 0

    def test_investment_bank_basic(self, sample_transactions):
        """Тест базового расчета инвесткопилки."""
        savings = investment_bank('2024-01', sample_transactions, 100)
        assert isinstance(savings, float)
        assert savings >= 0

    def test_simple_search_found(self, sample_transactions):
        """Тест поиска транзакций - найденные результаты."""
        results = simple_search("Лента", sample_transactions)
        assert len(results) == 1
        assert results[0]["Описание"] == "Покупка в Лента"

    def test_simple_search_not_found(self, sample_transactions):
        """Тест поиска транзакций - результаты не найдены."""
        results = simple_search("Несуществующий", sample_transactions)
        assert len(results) == 0

    def test_search_by_phone_numbers_basic(self):
        """Базовый тест поиска номеров телефонов."""
        transactions = [
            {"Описание": "Без номера"},
            {"Описание": "С номером +7 921 111-22-33"}
        ]
        results = search_by_phone_numbers(transactions)
        # Проверяем что функция работает без ошибок
        assert isinstance(results, list)

    def test_search_by_phone_numbers_empty(self):
        """Тест поиска номеров в пустом списке."""
        results = search_by_phone_numbers([])
        assert len(results) == 0

    def test_search_person_transfers_basic(self):
        """Базовый тест поиска переводов физлицам."""
        transactions = [
            {"Категория": "Переводы", "Описание": "Перевод Ивану И."},
            {"Категория": "Супермаркеты", "Описание": "Покупка"}
        ]
        results = search_person_transfers(transactions)
        assert isinstance(results, list)

    def test_investment_bank_empty_transactions(self):
        """Тест инвесткопилки с пустым списком транзакций."""
        savings = investment_bank('2024-01', [], 100)
        assert savings == 0.0
