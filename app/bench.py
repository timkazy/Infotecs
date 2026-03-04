"""HTTP Benchmark — тестирование доступности серверов."""
import argparse
import asyncio
from pathlib import Path

from core.models import HostStats
from core.validator import parse_hosts, validate_count, validate_timeout, ValidationError, validate_url
from utils.requester import make_request
from utils.printer import print_stats


def parse_args() -> argparse.Namespace:
    """Парсит аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description='Тестирование доступности серверов по HTTP/HTTPS'
    )
    
    # Группа для взаимно исключающих аргументов
    host_group = parser.add_mutually_exclusive_group(required=True)
    host_group.add_argument(
        '-H', '--hosts',
        help='Хосты через запятую (например: https://ya.ru,https://google.com)'
    )
    host_group.add_argument(
        '-F', '--file',
        type=Path,
        help='Файл со списком хостов (по одному на строке)'
    )
    
    parser.add_argument(
        '-C', '--count',
        default='1',
        help='Количество запросов к каждому хосту (по умолчанию 1)'
    )
    parser.add_argument(
        '-T', '--timeout',
        default='10',
        help='Таймаут запроса в секундах (по умолчанию 10)'
    )
    parser.add_argument(
        '-O', '--output',
        type=Path,
        help='Файл для вывода результатов (по умолчанию в консоль)'
    )
    
    return parser.parse_args()


def load_hosts_from_file(file_path: Path) -> list[str]:
    """
    Загружает хосты из файла.
    
    Args:
        file_path: Путь до файла со списком хостов.
    
    Returns:
        Список валидных URL.
    """
    if not file_path.exists():
        raise ValidationError(f"Файл не найден: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    
    if not lines:
        raise ValidationError("Файл пустой")
    
    # Валидируем каждый URL
    return [validate_url(line) for line in lines]


async def test_host(url: str, count: int, timeout: float) -> HostStats:
    """
    Тестирует хост, выполняя count запросов.
    
    Args:
        url: Адрес хоста.
        count: Количество запросов.
        timeout: Таймаут в секундах.
    
    Returns:
        HostStats со статистикой.
    """
    stats = HostStats(host=url, count=count)
    
    # Создаем задачи для всех запросов
    tasks = [make_request(url, timeout) for _ in range(count)]
    results = await asyncio.gather(*tasks)
    
    # Добавляем результаты в статистику
    for result in results:
        stats.add_result(result)
    
    return stats


async def main() -> None:
    """Точка входа."""
    args = parse_args()
    
    try:
        # Валидация параметров
        count = validate_count(args.count)
        timeout = validate_timeout(args.timeout)
        
        # Загрузка хостов
        if args.hosts:
            urls = parse_hosts(args.hosts)
        else:
            urls = load_hosts_from_file(args.file)
        
        # Тестирование каждого хоста
        tasks = [test_host(url, count, timeout) for url in urls]
        stats_list = await asyncio.gather(*tasks)
        
        # Вывод результатов
        print_stats(stats_list, str(args.output) if args.output else None)
    
    except ValidationError as e:
        print(f"Ошибка валидации: {e}")
        exit(1)
    except KeyboardInterrupt:
        print("\nПрервано пользователем")
        exit(1)


if __name__ == '__main__':
    asyncio.run(main())
