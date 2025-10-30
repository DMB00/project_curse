import json
import logging
from datetime import datetime

try:
    import pandas as pd
    from src.views import main_page, events_page
    from src.services import (
        profitable_cashback_categories,
        investment_bank,
        simple_search,
        search_by_phone_numbers,
        search_person_transfers
    )
    from src.reports import spending_by_category, spending_by_weekday
    from src.utils import load_transactions

    DEPENDENCIES_AVAILABLE = True
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    DEPENDENCIES_AVAILABLE = False

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def demo_all_functionality():
    """Демонстрация всей реализованной функциональности."""
    if not DEPENDENCIES_AVAILABLE:
        print("Не все зависимости доступны. Убедитесь, что установлены pandas, requests и другие библиотеки.")
        return

    try:
        print("=== ДЕМОНСТРАЦИЯ ФУНКЦИОНАЛЬНОСТИ ПРОЕКТА ===\n")

        # 1. Главная страница
        print("1. ГЛАВНАЯ СТРАНИЦА")
        main_response = main_page('2024-01-15 14:30:00')
        print(f"Приветствие: {main_response.get('greeting')}")
        print(f"Количество карт: {len(main_response.get('cards', []))}")
        print()

        # 2. Страница событий
        print("2. СТРАНИЦА СОБЫТИЙ")
        events_response = events_page('2024-01-15', 'M')
        print(f"Общие расходы: {events_response.get('expenses', {}).get('total_amount', 0)}")
        print(f"Общие поступления: {events_response.get('income', {}).get('total_amount', 0)}")
        print()

        # 3. Загрузка транзакций для сервисов
        print("3. СЕРВИСЫ")
        try:
            transactions_df = load_transactions('data/operations.xlsx')
            transactions_list = transactions_df.to_dict('records')

            # Выгодные категории кешбэка
            cashback_categories = profitable_cashback_categories(transactions_list, 2024, 1)
            print(f"Выгодные категории кешбэка: {cashback_categories}")

            # Инвесткопилка
            savings = investment_bank('2024-01', transactions_list, 50)
            print(f"Сумма в инвесткопилке: {savings:.2f} руб.")

            # Простой поиск
            search_results = simple_search("Лента", transactions_list)
            print(f"Найдено транзакций по запросу 'Лента': {len(search_results)}")

            # Поиск по номерам телефонов
            phone_transactions = search_by_phone_numbers(transactions_list)
            print(f"Транзакций с номерами телефонов: {len(phone_transactions)}")

            # Поиск переводов физлицам
            person_transfers = search_person_transfers(transactions_list)
            print(f"Переводов физлицам: {len(person_transfers)}")

        except Exception as e:
            print(f"Ошибка загрузки данных: {e}")
            print("Создайте тестовые данные: python create_sample_data.py")

        print("\n=== ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА ===")

    except Exception as e:
        logger.error(f"Ошибка демонстрации функциональности: {e}")
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    demo_all_functionality()
