import json
import logging
from datetime import datetime, timedelta
from typing import Optional, Callable, Any
from functools import wraps

import pandas as pd

logger = logging.getLogger(__name__)


def report_decorator(filename: Optional[str] = None) -> Callable:
    """
    Декоратор для записи результатов отчетов в файл.

    Args:
        filename: Имя файла для сохранения

    Returns:
        Декорированная функция
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            result = func(*args, **kwargs)

            # Генерируем имя файла если не указано
            if filename is None:
                current_time = datetime.now().strftime('%Y%m%d_%H%M%S')
                report_filename = f"report_{func.__name__}_{current_time}.json"
            else:
                report_filename = filename

            # Сохраняем результат в файл
            try:
                with open(report_filename, 'w', encoding='utf-8') as f:
                    if isinstance(result, pd.DataFrame):
                        json.dump(result.to_dict('records'), f, ensure_ascii=False, indent=2)
                    else:
                        json.dump(result, f, ensure_ascii=False, indent=2)

                logger.info(f"Отчет сохранен в файл: {report_filename}")
            except Exception as e:
                logger.error(f"Ошибка сохранения отчета: {e}")

            return result

        return wrapper

    return decorator


@report_decorator()
def spending_by_category(
        transactions: pd.DataFrame,
        category: str,
        date: Optional[str] = None
) -> pd.DataFrame:
    """
    Анализирует траты по категории за последние 3 месяца.

    Args:
        transactions: DataFrame с транзакциями
        category: Категория для анализа
        date: Дата отсчета (по умолчанию текущая)

    Returns:
        DataFrame с тратами по месяцам
    """
    try:
        if date is None:
            end_date = datetime.now()
        else:
            end_date = datetime.strptime(date, '%Y-%m-%d')

        start_date = end_date - timedelta(days=90)

        # Фильтруем транзакции
        if 'Дата операции' in transactions.columns and 'Категория' in transactions.columns:
            mask = (
                    (transactions['Дата операции'] >= start_date) &
                    (transactions['Дата операции'] <= end_date) &
                    (transactions['Категория'] == category)
            )
            filtered_data = transactions[mask].copy()

            # Группируем по месяцам
            filtered_data['Месяц'] = filtered_data['Дата операции'].dt.to_period('M')
            monthly_spending = filtered_data.groupby('Месяц')['Сумма операции'].sum().reset_index()

            logger.info(f"Проанализированы траты по категории '{category}'")
            return monthly_spending
        else:
            logger.warning("Не найдены необходимые колонки в данных")
            return pd.DataFrame()

    except Exception as e:
        logger.error(f"Ошибка анализа трат по категории: {e}")
        return pd.DataFrame()


@report_decorator()
def spending_by_weekday(
        transactions: pd.DataFrame,
        date: Optional[str] = None
) -> pd.DataFrame:
    """
    Анализирует средние траты по дням недели за последние 3 месяца.

    Args:
        transactions: DataFrame с транзакциями
        date: Дата отсчета (по умолчанию текущая)

    Returns:
        DataFrame со средними тратами по дням недели
    """
    try:
        if date is None:
            end_date = datetime.now()
        else:
            end_date = datetime.strptime(date, '%Y-%m-%d')

        start_date = end_date - timedelta(days=90)

        # Фильтруем транзакции
        if 'Дата операции' in transactions.columns:
            mask = (
                    (transactions['Дата операции'] >= start_date) &
                    (transactions['Дата операции'] <= end_date)
            )
            filtered_data = transactions[mask].copy()

            # Добавляем день недели
            filtered_data['День недели'] = filtered_data['Дата операции'].dt.day_name()

            # Группируем по дням недели
            weekday_spending = filtered_data.groupby('День недели')['Сумма операции'].mean().reset_index()

            logger.info("Проанализированы траты по дням недели")
            return weekday_spending
        else:
            logger.warning("Не найдена колонка 'Дата операции' в данных")
            return pd.DataFrame()

    except Exception as e:
        logger.error(f"Ошибка анализа трат по дням недели: {e}")
        return pd.DataFrame()
