"""Вывод статистики."""
from core.models import HostStats


def format_stats(stats: list[HostStats]) -> str:
    """
    Форматирует статистику для вывода.
    
    Args:
        stats: Список статистики по хостам.
    
    Returns:
        Отформатированная строка.
    """
    lines = []
    
    for stat in stats:
        lines.append(f"=== {stat.host} ===")
        lines.append(f"Success: {stat.success}")
        lines.append(f"Failed: {stat.failed}")
        lines.append(f"Errors: {stat.errors}")
        lines.append(f"Min: {stat.min_time:.3f}ms")
        lines.append(f"Max: {stat.max_time:.3f}ms")
        lines.append(f"Avg: {stat.avg_time:.3f}ms")
        lines.append("")  # пустая строка между хостами
    
    return "\n".join(lines)


def print_stats(stats: list[HostStats], output_file: str | None = None) -> None:
    """
    Выводит статистику в консоль или файл.
    
    Args:
        stats: Список статистики по хостам.
        output_file: Путь до файла для вывода (если None — в консоль).
    """
    output = format_stats(stats)
    
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(output)
    else:
        print(output)
