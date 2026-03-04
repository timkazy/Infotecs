"""Тесты для requester."""
import pytest
from unittest.mock import AsyncMock, patch
from core.models import RequestResult
from utils.requester import make_request


@pytest.mark.asyncio
async def test_successful_request():
    """Тест успешного запроса."""
    mock_response = AsyncMock()
    mock_response.status_code = 200
    mock_response.raise_for_status = AsyncMock()

    with patch('httpx.AsyncClient.get', return_value=mock_response):
        result = await make_request("https://example.com")

        assert result.success is True
        assert result.status_code == 200
        assert result.latency > 0


@pytest.mark.asyncio
async def test_server_error():
    """Тест ошибки сервера (5xx)."""
    mock_response = AsyncMock()
    mock_response.status_code = 500

    with patch('httpx.AsyncClient.get', return_value=mock_response):
        result = await make_request("https://example.com")

        assert result.success is False
        assert result.error_type == "server"


@pytest.mark.asyncio
async def test_client_error():
    """Тест ошибки клиента (4xx)."""
    mock_response = AsyncMock()
    mock_response.status_code = 404

    with patch('httpx.AsyncClient.get', return_value=mock_response):
        result = await make_request("https://example.com")

        assert result.success is False
        assert result.error_type == "client"


@pytest.mark.asyncio
async def test_request_error():
    """Тест ошибки запроса (timeout/connect)."""
    with patch('httpx.AsyncClient.get', side_effect=Exception("Timeout")):
        result = await make_request("https://example.com")

        assert result.success is False
        assert result.error_type in ("timeout", "connect", "request", "unknown")
