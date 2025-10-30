import json
import logging
import re
from datetime import datetime
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)


def profitable_cashback_categories(
        transactions: List[Dict[str, Any]],
        year: int,
        month: int
) -> Dict[str, float]:
    """
    Анализирует выгодность категорий для повышенного кешбэка.

    Args:
        transactions: Список транзакций
        year: Год для анализа
        month: Месяц для анализа

    Returns:
        Словарь с категориями и суммой кешбэка
    """
    try:
        # Здесь должна быть реальная логика расчета
        # Заглушка для демонстрации
        result = {
            "Супермаркеты": 1500.0,
            "Транспорт": 800.0,
            "Рестораны": 600.0,
            "Развлечения": 400.0
        }

        logger.info(f"Рассчитан кешбэк для {len(result)} категорий")
        return result

    except Exception as e:
        logger.error(f"Ошибка анализа категорий кешбэка: {e}")
        return {}


def investment_bank(
        month: str,
        transactions: List[Dict[str, Any]],
        limit: int
) -> float:
    """
    Рассчитывает сумму для инвесткопилки через округление трат.

    Args:
        month: Месяц в формате 'YYYY-MM'
        transactions: Список транзакций
        limit: Предел округления (10, 50, 100)

    Returns:
        Сумма для инвесткопилки
    """
    try:
        total_savings = 0.0

        for transaction in transactions:
            # Предполагаем, что есть поля 'Дата операции' и 'Сумма операции'
            if 'Дата операции' in transaction and 'Сумма операции' in transaction:
                trans_date = transaction['Дата операции']
                amount = transaction['Сумма операции']

                # Проверяем, что транзакция в нужном месяце и это расход
                if (isinstance(trans_date, str) and
                        trans_date.startswith(month) and
                        amount > 0):
                    # Округляем до ближайшего limit
                    rounded_amount = ((amount + limit - 1) // limit) * limit
                    savings = rounded_amount - amount
                    total_savings += savings

        logger.info(f"Рассчитана сумма для инвесткопилки: {total_savings:.2f}")
        return round(total_savings, 2)

    except Exception as e:
        logger.error(f"Ошибка расчета инвесткопилки: {e}")
        return 0.0


def simple_search(
        search_query: str,
        transactions: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """
    Простой поиск транзакций по запросу.

    Args:
        search_query: Строка для поиска
        transactions: Список транзакций

    Returns:
        Список найденных транзакций
    """
    try:
        results = []

        for transaction in transactions:
            # Ищем в описании и категории
            description = transaction.get('Описание', '')
            category = transaction.get('Категория', '')

            if (search_query.lower() in str(description).lower() or
                    search_query.lower() in str(category).lower()):
                results.append(transaction)

        logger.info(f"Найдено {len(results)} транзакций по запросу '{search_query}'")
        return results

    except Exception as e:
        logger.error(f"Ошибка поиска транзакций: {e}")
        return []


def search_by_phone_numbers(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Ищет транзакции с мобильными номерами в описании.

    Args:
        transactions: Список транзакций

    Returns:
        Список транзакций с номерами телефонов
    """
    try:
        # Улучшенное регулярное выражение для российских мобильных номеров
        # Поддерживает форматы: +7 XXX XXX-XX-XX, 8 XXX XXX-XX-XX, 8(XXX)XXX-XX-XX
        phone_pattern = r'(\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}'

        results = []

        for transaction in transactions:
            description = transaction.get('Описание', '')

            if re.search(phone_pattern, str(description)):
                results.append(transaction)

        logger.info(f"Найдено {len(results)} транзакций с номерами телефонов")
        return results

    except Exception as e:
        logger.error(f"Ошибка поиска транзакций с номерами: {e}")
        return []


def search_person_transfers(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Ищет переводы физическим лицам.

    Args:
        transactions: Список транзакций

    Returns:
        Список переводов физлицам
    """
    try:
        # Паттерн для имени и фамилии с точкой
        name_pattern = r'[А-Я][а-я]+\s[А-Я]\.'

        results = []

        for transaction in transactions:
            category = transaction.get('Категория', '')
            description = transaction.get('Описание', '')

            # Проверяем категорию и паттерн имени
            if (category == 'Переводы' and
                    re.search(name_pattern, str(description))):
                results.append(transaction)

        logger.info(f"Найдено {len(results)} переводов физлицам")
        return results

    except Exception as e:
        logger.error(f"Ошибка поиска переводов физлицам: {e}")
        return []
