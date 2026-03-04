"""Модели для анализа статистики запросов."""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class RequestResult:
    """Результат одного HTTP-запроса."""
    success: bool
    status_code: Optional[int] = None
    latency: float = 0.0
    error_type: Optional[str] = None
    error_message: Optional[str] = None


@dataclass
class HostStats:
    """Статистика по хосту."""
    host: str
    count: int
    success: int = 0
    failed: int = 0
    errors: int = 0
    latencies: list[float] = field(default_factory=list, repr=False)

    def add_result(self, result: RequestResult) -> None:
        """Добавляет результат запроса в статистику."""
        if result.success:
            self.success += 1
            self.latencies.append(result.latency)
        elif result.error_type in ("client", "server"):
            self.failed += 1
        else:
            self.errors += 1

    @property
    def min_time(self) -> float:
        return min(self.latencies) if self.latencies else 0.0

    @property
    def max_time(self) -> float:
        return max(self.latencies) if self.latencies else 0.0

    @property
    def avg_time(self) -> float:
        if not self.latencies:
            return 0.0
        return sum(self.latencies) / len(self.latencies)
