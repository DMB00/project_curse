import pytest
from unittest.mock import patch
import pandas as pd
from datetime import datetime, timedelta
from src.reports import spending_by_category, spending_by_weekday


class TestReports:
    """Тесты для отчетов."""

    @pytest.fixture
    def sample_transactions(self):
        """Фикстура с тестовыми транзакциями."""
        data = {
            'Дата операции': [
                datetime(2024, 1, 10),
                datetime(2024, 1, 15),
                datetime(2024, 2, 5),
                datetime(2024, 3, 20)
            ],
            'Сумма операции': [1000.0, 500.0, 750.0, 300.0],
            'Категория': ['Супермаркеты', 'Супермаркеты', 'Рестораны', 'Супермаркеты']
        }
        return pd.DataFrame(data)

    def test_spending_by_category_success(self, sample_transactions):
        """Тест анализа трат по категории."""
        result = spending_by_category(sample_transactions, 'Супермаркеты', '2024-03-20')

        assert isinstance(result, pd.DataFrame)
        assert not result.empty

    def test_spending_by_category_no_data(self, sample_transactions):
        """Тест анализа трат по несуществующей категории."""
        result = spending_by_category(sample_transactions, 'Несуществующая', '2024-03-20')
        assert isinstance(result, pd.DataFrame)

    def test_spending_by_category_default_date(self, sample_transactions):
        """Тест анализа трат с датой по умолчанию."""
        with patch('src.reports.datetime') as mock_datetime:
            mock_datetime.now.return_value = datetime(2024, 3, 20)
            result = spending_by_category(sample_transactions, 'Супермаркеты')
            assert isinstance(result, pd.DataFrame)

    def test_spending_by_weekday_success(self, sample_transactions):
        """Тест анализа трат по дням недели."""
        result = spending_by_weekday(sample_transactions, '2024-03-20')
        assert isinstance(result, pd.DataFrame)

    def test_spending_by_weekday_default_date(self, sample_transactions):
        """Тест анализа трат по дням недели с датой по умолчанию."""
        with patch('src.reports.datetime') as mock_datetime:
            mock_datetime.now.return_value = datetime(2024, 3, 20)
            result = spending_by_weekday(sample_transactions)
            assert isinstance(result, pd.DataFrame)

    def test_spending_by_weekday_missing_columns(self):
        """Тест анализа трат с отсутствующими колонками."""
        empty_df = pd.DataFrame()
        result = spending_by_weekday(empty_df, '2024-03-20')
        assert isinstance(result, pd.DataFrame)
        assert result.empty
        