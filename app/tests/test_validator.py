"""Тесты для валидатора."""
import pytest
from core.validator import validate_url, validate_count, validate_timeout, parse_hosts, ValidationError


class TestValidateUrl:
    """Тесты валидации URL."""

    def test_valid_url(self):
        assert validate_url("https://example.com/path") == "https://example.com/path"

    def test_invalid_no_protocol(self):
        with pytest.raises(ValidationError):
            validate_url("example.com")

    def test_invalid_ftp_protocol(self):
        with pytest.raises(ValidationError):
            validate_url("ftp://example.com")

    def test_invalid_empty(self):
        with pytest.raises(ValidationError):
            validate_url("")


class TestValidateCount:
    """Тесты валидации count."""

    def test_valid_positive(self):
        assert validate_count("5") == 5

    def test_invalid_zero(self):
        with pytest.raises(ValidationError):
            validate_count("0")

    def test_invalid_negative(self):
        with pytest.raises(ValidationError):
            validate_count("-5")


class TestValidateTimeout:
    """Тесты валидации timeout."""

    def test_valid_float(self):
        assert validate_timeout("5.5") == 5.5

    def test_invalid_zero(self):
        with pytest.raises(ValidationError):
            validate_timeout("0")

    def test_invalid_negative(self):
        with pytest.raises(ValidationError):
            validate_timeout("-10")


class TestParseHosts:
    """Тесты парсинга списка хостов."""

    def test_multiple_hosts(self):
        result = parse_hosts("https://ya.ru, https://google.com ")
        assert result == ["https://ya.ru", "https://google.com"]

    def test_empty_string(self):
        with pytest.raises(ValidationError):
            parse_hosts("")

    def test_invalid_host_in_list(self):
        with pytest.raises(ValidationError):
            parse_hosts("https://ya.ru,invalid-url")
