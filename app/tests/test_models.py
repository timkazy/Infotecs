"""Тесты для моделей."""
from core.models import RequestResult, HostStats


class TestRequestResult:
    """Тесты RequestResult."""

    def test_successful_result(self):
        result = RequestResult(success=True, status_code=200, latency=45.5)
        assert result.success is True
        assert result.status_code == 200
        assert result.latency == 45.5
        assert result.error_type is None

    def test_failed_result_with_error(self):
        result = RequestResult(
            success=False,
            error_type="timeout",
            error_message="Превышено время ожидания"
        )
        assert result.success is False
        assert result.error_type == "timeout"


class TestHostStats:
    """Тесты HostStats."""

    def test_add_results(self):
        stats = HostStats(host="https://example.com", count=3)
        stats.add_result(RequestResult(success=True, latency=40.0))
        stats.add_result(RequestResult(success=True, latency=60.0))
        stats.add_result(RequestResult(success=False, error_type="server", status_code=500))

        assert stats.success == 2
        assert stats.failed == 1
        assert stats.min_time == 40.0
        assert stats.max_time == 60.0
        assert stats.avg_time == 50.0

    def test_add_error(self):
        stats = HostStats(host="https://example.com", count=1)
        stats.add_result(RequestResult(success=False, error_type="timeout"))

        assert stats.errors == 1
        assert stats.failed == 0

    def test_empty_latencies(self):
        stats = HostStats(host="https://example.com", count=0)
        assert stats.min_time == 0.0
        assert stats.max_time == 0.0
        assert stats.avg_time == 0.0
