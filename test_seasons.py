from datetime import date
import pytest
from seasons import calculate_minutes, format_words


def test_calculate_minutes():
    assert calculate_minutes("2025-12-11", date(2026, 12, 11)) == 525600
    assert calculate_minutes("2024-12-11", date(2026, 12, 11)) == 1051200


def test_invalid_date():
    with pytest.raises(ValueError):
        calculate_minutes("January 1, 2000", date(2026, 12, 11))
    with pytest.raises(ValueError):
        calculate_minutes("2000/01/01", date(2026, 12, 11))


def test_format_words():
    assert format_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert format_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
