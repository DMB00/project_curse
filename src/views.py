import json
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional

import pandas as pd

from src.utils import (
    get_greeting,
    get_currency_rates,
    get_stock_prices,
    filter_transactions_by_date,
    load_transactions
)

logger = logging.getLogger(__name__)


def main_page(date_time: str, transactions_file: str = 'data/operations.xlsx') -> Dict[str, Any]:
    """
    Генерирует JSON для главной страницы.

    Args:
        date_time: Дата и время в формате 'YYYY-MM-DD HH:MM:SS'
        transactions_file: Путь к файлу с транзакциями

    Returns:
        JSON-ответ для главной страницы
    """
    try:
        # Загрузка транзакций
        transactions = load_transactions(transactions_file)

        # Приветствие
        greeting = get_greeting(date_time)

        # Загрузка пользовательских настроек
        with open('user_settings.json', 'r', encoding='utf-8') as f:
            user_settings = json.load(f)

        # Расчет данных по картам (заглушка)
        cards = [
            {
                "last_digits": "5814",
                "total_spent": 1262.00,
                "cashback": 12.62
            },
            {
                "last_digits": "7512",
                "total_spent": 7.94,
                "cashback": 0.08
            }
        ]

        # Топ транзакций (заглушка)
        top_transactions = [
            {
                "date": "21.12.2021",
                "amount": 1198.23,
                "category": "Переводы",
                "description": "Перевод Кредитная карта. ТП 10.2 RUR"
            },
            {
                "date": "20.12.2021",
                "amount": 829.00,
                "category": "Супермаркеты",
                "description": "Лента"
            }
        ]

        # Курсы валют
        currency_rates = get_currency_rates(user_settings['user_currencies'])

        # Цены акций
        stock_prices = get_stock_prices(user_settings['user_stocks'])

        response = {
            "greeting": greeting,
            "cards": cards,
            "top_transactions": top_transactions,
            "currency_rates": currency_rates,
            "stock_prices": stock_prices
        }

        logger.info("Успешно сгенерирован ответ для главной страницы")
        return response

    except Exception as e:
        logger.error(f"Ошибка генерации главной страницы: {e}")
        return {"error": str(e)}


def events_page(
        date_str: str,
        period: str = 'M',
        transactions_file: str = 'data/operations.xlsx'
) -> Dict[str, Any]:
    """
    Генерирует JSON для страницы событий.

    Args:
        date_str: Дата в формате 'YYYY-MM-DD'
        period: Период ('W', 'M', 'Y', 'ALL')
        transactions_file: Путь к файлу с транзакциями

    Returns:
        JSON-ответ для страницы событий
    """
    try:
        # Загрузка транзакций
        transactions = load_transactions(transactions_file)

        # Фильтрация по дате
        filtered_transactions = filter_transactions_by_date(transactions, date_str, period)

        # Загрузка пользовательских настроек
        with open('user_settings.json', 'r', encoding='utf-8') as f:
            user_settings = json.load(f)

        # Расчет расходов и поступлений (заглушка)
        expenses = {
            "total_amount": 32101,
            "main": [
                {"category": "Супермаркеты", "amount": 17319},
                {"category": "Фастфуд", "amount": 3324},
                {"category": "Топливо", "amount": 2289}
            ],
            "transfers_and_cash": [
                {"category": "Наличные", "amount": 500},
                {"category": "Переводы", "amount": 200}
            ]
        }

        income = {
            "total_amount": 54271,
            "main": [
                {"category": "Пополнение_BANK007", "amount": 33000},
                {"category": "Проценты_на_остаток", "amount": 1242}
            ]
        }

        # Курсы валют
        currency_rates = get_currency_rates(user_settings['user_currencies'])

        # Цены акций
        stock_prices = get_stock_prices(user_settings['user_stocks'])

        response = {
            "expenses": expenses,
            "income": income,
            "currency_rates": currency_rates,
            "stock_prices": stock_prices
        }

        logger.info("Успешно сгенерирован ответ для страницы событий")
        return response

    except Exception as e:
        logger.error(f"Ошибка генерации страницы событий: {e}")
        return {"error": str(e)}
