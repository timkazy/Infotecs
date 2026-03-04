"""Валидация входных параметров."""
import re
from typing import Final

# Regex для проверки URL (http/https + домен)
URL_PATTERN: Final = re.compile(r'^https?://[\w.-]+\.[a-zA-Z]{2,}(?:/[\w./-]*)?$')


class ValidationError(ValueError):
    """Исключение для ошибок валидации."""
    pass


def validate_url(url: str) -> str:
    """
    Проверяет формат URL.
    
    Args:
        url: Строка для проверки.
    
    Returns:
        URL, если валиден.
    
    Raises:
        ValidationError: Если формат некорректен.
    """
    url = url.strip()
    if not URL_PATTERN.match(url):
        raise ValidationError(f"Невалидный URL: {url}")
    return url


def validate_count(value: str) -> int:
    """
    Проверяет, что count — положительное целое число.
    
    Args:
        value: Строка для проверки.
    
    Returns:
        Число запросов.
    
    Raises:
        ValidationError: Если значение некорректно.
    """
    try:
        count = int(value)
        if count <= 0:
            raise ValidationError("Количество запросов должно быть больше 0")
        return count
    except ValueError:
        raise ValidationError(f"Количество запросов должно быть числом, получено: {value}")


def validate_timeout(value: str) -> float:
    """
    Проверяет, что timeout — положительное число.
    
    Args:
        value: Строка для проверки.
    
    Returns:
        Таймаут в секундах.
    
    Raises:
        ValidationError: Если значение некорректно.
    """
    try:
        timeout = float(value)
        if timeout <= 0:
            raise ValidationError("Таймаут должен быть больше 0")
        return timeout
    except ValueError:
        raise ValidationError(f"Таймаут должен быть числом, получено: {value}")


def parse_hosts(hosts_str: str) -> list[str]:
    """
    Разбивает строку хостов на список и валидирует каждый.
    
    Args:
        hosts_str: Строка хостов через запятую.
    
    Returns:
        Список валидных URL.
    
    Raises:
        ValidationError: Если хотя бы один URL некорректен.
    """
    if not hosts_str:
        raise ValidationError("Список хостов не может быть пустым")
    
    urls = [url.strip() for url in hosts_str.split(',') if url.strip()]
    return [validate_url(url) for url in urls]
