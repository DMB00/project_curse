import pytest
from unittest.mock import patch, MagicMock
from src.main import demo_all_functionality


class TestMain:
    """Тесты для основного модуля."""

    @patch('src.main.DEPENDENCIES_AVAILABLE', True)
    @patch('src.main.main_page')
    @patch('src.main.events_page')
    @patch('src.main.load_transactions')
    @patch('src.main.profitable_cashback_categories')
    @patch('src.main.investment_bank')
    @patch('src.main.simple_search')
    @patch('src.main.search_by_phone_numbers')
    @patch('src.main.search_person_transfers')
    def test_demo_all_functionality_success(
            self, mock_person_transfers, mock_phone_numbers, mock_simple_search,
            mock_investment, mock_cashback, mock_load, mock_events, mock_main
    ):
        """Тест успешной демонстрации функциональности."""
        # Мокаем все зависимости
        mock_main.return_value = {'greeting': 'Добрый день', 'cards': []}
        mock_events.return_value = {'expenses': {'total_amount': 1000}, 'income': {'total_amount': 2000}}
        mock_load.return_value = MagicMock()
        mock_load.return_value.to_dict.return_value = [{'test': 'data'}]
        mock_cashback.return_value = {'Категория': 100}
        mock_investment.return_value = 50.0
        mock_simple_search.return_value = []
        mock_phone_numbers.return_value = []
        mock_person_transfers.return_value = []

        # Запускаем демонстрацию
        demo_all_functionality()

        # Проверяем, что функции были вызваны
        mock_main.assert_called_once()
        mock_events.assert_called_once()

    @patch('src.main.DEPENDENCIES_AVAILABLE', False)
    def test_demo_all_functionality_no_dependencies(self):
        """Тест демонстрации без зависимостей."""
        demo_all_functionality()

    @patch('src.main.DEPENDENCIES_AVAILABLE', True)
    @patch('src.main.main_page')
    @patch('src.main.load_transactions')
    def test_demo_all_functionality_load_error(self, mock_load, mock_main):
        """Тест демонстрации с ошибкой загрузки данных."""
        mock_main.return_value = {'greeting': 'Добрый день'}
        mock_load.side_effect = Exception("Load error")

        demo_all_functionality()

