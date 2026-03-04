"""Асинхронные HTTP-запросы."""
import time
import httpx
from core.models import RequestResult

DEFAULT_TIMEOUT: float = 10.0


async def make_request(url: str, timeout: float = DEFAULT_TIMEOUT) -> RequestResult:
    """
    Выполняет HTTP GET запрос к указанному URL.
    
    Args:
        url: Адрес для запроса.
        timeout: Таймаут в секундах.
    
    Returns:
        RequestResult с результатом запроса.
    """
    start_time = time.perf_counter()
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, timeout=timeout)
            latency = (time.perf_counter() - start_time) * 1000  # в миллисекундах
            
            # Проверяем статус код
            if response.status_code >= 400:
                if response.status_code >= 500:
                    return RequestResult(
                        success=False,
                        status_code=response.status_code,
                        latency=latency,
                        error_type="server",
                        error_message=f"Ошибка сервера: {response.status_code}"
                    )
                else:
                    return RequestResult(
                        success=False,
                        status_code=response.status_code,
                        latency=latency,
                        error_type="client",
                        error_message=f"Ошибка клиента: {response.status_code}"
                    )
            
            return RequestResult(
                success=True,
                status_code=response.status_code,
                latency=latency
            )
    
    except httpx.TimeoutException as e:
        return RequestResult(
            success=False,
            latency=(time.perf_counter() - start_time) * 1000,
            error_type="timeout",
            error_message=f"Превышено время ожидания: {e}"
        )
    
    except httpx.ConnectError as e:
        return RequestResult(
            success=False,
            latency=(time.perf_counter() - start_time) * 1000,
            error_type="connect",
            error_message=f"Не удалось подключиться: {e}"
        )
    
    except httpx.RequestError as e:
        return RequestResult(
            success=False,
            latency=(time.perf_counter() - start_time) * 1000,
            error_type="request",
            error_message=f"Ошибка запроса: {e}"
        )
    
    except Exception as e:
        return RequestResult(
            success=False,
            latency=(time.perf_counter() - start_time) * 1000,
            error_type="unknown",
            error_message=f"Неизвестная ошибка: {e}"
        )
