import pytest
import json
from unittest.mock import patch, mock_open, MagicMock
from src.views import main_page, events_page


class TestViews:
    """Тесты для views."""

    @patch('src.views.load_transactions')
    @patch('src.views.get_greeting')
    @patch('src.views.get_currency_rates')
    @patch('src.views.get_stock_prices')
    def test_main_page_success(self, mock_stocks, mock_currency, mock_greeting, mock_load):
        """Тест успешной генерации главной страницы."""
        # Мокаем зависимости
        mock_greeting.return_value = "Добрый день"
        mock_currency.return_value = [{"currency": "USD", "rate": 73.21}]
        mock_stocks.return_value = [{"stock": "AAPL", "price": 150.12}]

        # Мокаем DataFrame
        mock_df = MagicMock()
        mock_load.return_value = mock_df

        # Мокаем файл настроек
        settings_data = {
            "user_currencies": ["USD", "EUR"],
            "user_stocks": ["AAPL", "AMZN"]
        }

        with patch('builtins.open', mock_open(read_data=json.dumps(settings_data))):
            result = main_page('2024-01-15 14:30:00')

        assert isinstance(result, dict)
        assert 'greeting' in result
        assert 'cards' in result
        assert 'top_transactions' in result
        assert 'currency_rates' in result
        assert 'stock_prices' in result
        assert result['greeting'] == "Добрый день"

    @patch('src.views.load_transactions')
    def test_main_page_error(self, mock_load):
        """Тест главной страницы с ошибкой."""
        mock_load.side_effect = Exception("Load error")

        result = main_page('2024-01-15 14:30:00')
        assert 'error' in result

    @patch('src.views.load_transactions')
    @patch('src.views.filter_transactions_by_date')
    @patch('src.views.get_currency_rates')
    @patch('src.views.get_stock_prices')
    def test_events_page_success(self, mock_stocks, mock_currency, mock_filter, mock_load):
        """Тест успешной генерации страницы событий."""
        # Мокаем зависимости
        mock_currency.return_value = [{"currency": "USD", "rate": 73.21}]
        mock_stocks.return_value = [{"stock": "AAPL", "price": 150.12}]

        # Мокаем DataFrame
        mock_df = MagicMock()
        mock_load.return_value = mock_df
        mock_filter.return_value = mock_df

        # Мокаем файл настроек
        settings_data = {
            "user_currencies": ["USD", "EUR"],
            "user_stocks": ["AAPL", "AMZN"]
        }

        with patch('builtins.open', mock_open(read_data=json.dumps(settings_data))):
            result = events_page('2024-01-15', 'M')

        assert isinstance(result, dict)
        assert 'expenses' in result
        assert 'income' in result
        assert 'currency_rates' in result
        assert 'stock_prices' in result

    @patch('src.views.load_transactions')
    def test_events_page_error(self, mock_load):
        """Тест страницы событий с ошибкой."""
        mock_load.side_effect = Exception("Load error")

        result = events_page('2024-01-15', 'M')
        assert 'error' in result

    @patch('src.views.load_transactions')
    @patch('src.views.filter_transactions_by_date')
    def test_events_page_different_periods(self, mock_filter, mock_load):
        """Тест страницы событий с разными периодами."""
        mock_df = MagicMock()
        mock_load.return_value = mock_df
        mock_filter.return_value = mock_df

        settings_data = {
            "user_currencies": ["USD"],
            "user_stocks": ["AAPL"]
        }

        periods = ['W', 'M', 'Y', 'ALL']
        for period in periods:
            with patch('builtins.open', mock_open(read_data=json.dumps(settings_data))):
                result = events_page('2024-01-15', period)
                assert isinstance(result, dict)
