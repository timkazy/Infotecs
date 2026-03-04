"""Фикстуры для тестов."""
import pytest
import pytest_asyncio
import httpx


@pytest_asyncio.fixture
async def http_client():
    """Асинхронный HTTP клиент для тестов."""
    async with httpx.AsyncClient() as client:
        yield client
