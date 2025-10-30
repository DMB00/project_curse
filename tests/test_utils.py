import pytest
from datetime import datetime
from unittest.mock import patch, mock_open, MagicMock
import json
import pandas as pd
from src.utils import (
    get_greeting,
    get_currency_rates,
    get_stock_prices,
    load_transactions,
    filter_transactions_by_date
)


class TestUtils:
    """Тесты для утилитных функций."""

    @pytest.mark.parametrize("time_str,expected", [
        ("2024-01-15 08:30:00", "Доброе утро"),
        ("2024-01-15 14:30:00", "Добрый день"),
        ("2024-01-15 19:30:00", "Добрый вечер"),
        ("2024-01-15 02:30:00", "Доброй ночи"),
    ])
    def test_get_greeting(self, time_str, expected):
        """Тест приветствий для разного времени суток."""
        assert get_greeting(time_str) == expected

    def test_get_greeting_invalid_format(self):
        """Тест приветствия с неверным форматом времени."""
        result = get_greeting("invalid-time")
        assert result == "Добрый день"

    @patch('src.utils.os.getenv')
    def test_get_currency_rates(self, mock_getenv):
        """Тест получения курсов валют."""
        mock_getenv.return_value = "test_key"
        currencies = ["USD", "EUR"]
        rates = get_currency_rates(currencies)

        assert isinstance(rates, list)
        assert len(rates) == 2

    @patch('src.utils.os.getenv')
    def test_get_stock_prices(self, mock_getenv):
        """Тест получения цен акций."""
        mock_getenv.return_value = "test_key"
        stocks = ["AAPL", "GOOGL"]
        prices = get_stock_prices(stocks)

        assert isinstance(prices, list)
        assert len(prices) == 2

    @patch('src.utils.pd.read_excel')
    def test_load_transactions_success(self, mock_read_excel):
        """Тест успешной загрузки транзакций."""
        test_data = {'col1': [1, 2], 'col2': [3, 4]}
        mock_df = pd.DataFrame(test_data)
        mock_read_excel.return_value = mock_df

        result = load_transactions("test.xlsx")
        assert len(result) == 2
        mock_read_excel.assert_called_once_with("test.xlsx")

    @patch('src.utils.pd.read_excel')
    def test_load_transactions_error(self, mock_read_excel):
        """Тест загрузки транзакций с ошибкой."""
        mock_read_excel.side_effect = Exception("File not found")

        with pytest.raises(Exception):
            load_transactions("test.xlsx")

    def test_filter_transactions_by_date_basic(self):
        """Базовый тест фильтрации транзакций."""
        # Простой тест без сложной логики дат
        test_data = {
            'Дата операции': [datetime(2024, 1, 1)],
            'Сумма': [100]
        }
        df = pd.DataFrame(test_data)

        result = filter_transactions_by_date(df, '2024-01-15', 'M')
        assert isinstance(result, pd.DataFrame)

    def test_filter_transactions_missing_date_column(self):
        """Тест фильтрации без колонки даты."""
        df = pd.DataFrame({'Other': [1, 2, 3]})

        result = filter_transactions_by_date(df, '2024-01-15', 'M')
        assert len(result) == 3

    def test_filter_transactions_empty_dataframe(self):
        """Тест фильтрации пустого DataFrame."""
        df = pd.DataFrame()

        result = filter_transactions_by_date(df, '2024-01-15', 'M')
        assert len(result) == 0

    def test_filter_transactions_invalid_period(self):
        """Тест фильтрации с неверным периодом."""
        test_data = {
            'Дата операции': [datetime(2024, 1, 1)],
            'Сумма': [100]
        }
        df = pd.DataFrame(test_data)

        result = filter_transactions_by_date(df, '2024-01-15', 'INVALID')
        assert len(result) == 1
