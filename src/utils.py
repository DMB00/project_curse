import json
import logging
import re
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

import pandas as pd
import requests
from dotenv import load_dotenv
import os

# Загрузка переменных окружения
load_dotenv()

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def load_transactions(file_path: str) -> pd.DataFrame:
    """
    Загружает транзакции из Excel файла.

    Args:
        file_path: Путь к Excel файлу

    Returns:
        DataFrame с транзакциями
    """
    try:
        df = pd.read_excel(file_path)
        logger.info(f"Успешно загружено {len(df)} транзакций")
        return df
    except Exception as e:
        logger.error(f"Ошибка загрузки файла: {e}")
        raise


def get_greeting(time_str: str) -> str:
    """
    Возвращает приветствие в зависимости от времени суток.

    Args:
        time_str: Строка времени в формате 'YYYY-MM-DD HH:MM:SS'

    Returns:
        Приветственная строка
    """
    try:
        time_obj = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
        hour = time_obj.hour

        if 5 <= hour < 12:
            return "Доброе утро"
        elif 12 <= hour < 17:
            return "Добрый день"
        elif 17 <= hour < 23:
            return "Добрый вечер"
        else:
            return "Доброй ночи"
    except ValueError as e:
        logger.error(f"Неверный формат времени: {e}")
        return "Добрый день"


def get_currency_rates(currencies: List[str]) -> List[Dict[str, Any]]:
    """
    Получает курсы валют через API.

    Args:
        currencies: Список валют

    Returns:
        Список словарей с курсами валют
    """
    # Здесь должен быть реальный API ключ
    api_key = os.getenv('CURRENCY_API_KEY')
    rates = []

    try:
        # Заглушка для демонстрации
        mock_rates = {'USD': 73.21, 'EUR': 87.08}

        for currency in currencies:
            if currency in mock_rates:
                rates.append({
                    'currency': currency,
                    'rate': mock_rates[currency]
                })

        logger.info(f"Получены курсы для {len(rates)} валют")
    except Exception as e:
        logger.error(f"Ошибка получения курсов валют: {e}")

    return rates


def get_stock_prices(stocks: List[str]) -> List[Dict[str, Any]]:
    """
    Получает цены акций через API.

    Args:
        stocks: Список акций

    Returns:
        Список словарей с ценами акций
    """
    # Здесь должен быть реальный API ключ
    api_key = os.getenv('STOCK_API_KEY')
    prices = []

    try:
        # Заглушка для демонстрации
        mock_prices = {
            'AAPL': 150.12,
            'AMZN': 3173.18,
            'GOOGL': 2742.39,
            'MSFT': 296.71,
            'TSLA': 1007.08
        }

        for stock in stocks:
            if stock in mock_prices:
                prices.append({
                    'stock': stock,
                    'price': mock_prices[stock]
                })

        logger.info(f"Получены цены для {len(prices)} акций")
    except Exception as e:
        logger.error(f"Ошибка получения цен акций: {e}")

    return prices


def filter_transactions_by_date(
        transactions: pd.DataFrame,
        date_str: str,
        period: str = 'M'
) -> pd.DataFrame:
    """
    Фильтрует транзакции по дате и периоду.

    Args:
        transactions: DataFrame с транзакциями
        date_str: Дата в формате 'YYYY-MM-DD'
        period: Период ('W', 'M', 'Y', 'ALL')

    Returns:
        Отфильтрованный DataFrame
    """
    try:
        end_date = datetime.strptime(date_str, '%Y-%m-%d')

        if period == 'W':
            start_date = end_date - timedelta(days=end_date.weekday())
        elif period == 'M':
            start_date = end_date.replace(day=1)
        elif period == 'Y':
            start_date = end_date.replace(month=1, day=1)
        elif period == 'ALL':
            return transactions
        else:
            raise ValueError(f"Неизвестный период: {period}")

        # Предполагаем, что в данных есть колонка 'Дата операции'
        if 'Дата операции' in transactions.columns:
            mask = (transactions['Дата операции'] >= start_date) & (transactions['Дата операции'] <= end_date)
            filtered_df = transactions[mask]
            logger.info(f"Отфильтровано {len(filtered_df)} транзакций за период {period}")
            return filtered_df
        else:
            logger.warning("Колонка 'Дата операции' не найдена")
            return transactions

    except Exception as e:
        logger.error(f"Ошибка фильтрации транзакций: {e}")
        return transactions
