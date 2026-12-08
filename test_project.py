import pytest
from project import parse_weight, calculate_feed, format_report

def test_parse_weight():
    # Test valid weights
    assert parse_weight("50.5") == 50.5
    assert parse_weight("100") == 100.0

    # Test invalid weights that should raise ValueErrors
    with pytest.raises(ValueError):
        parse_weight("-5")
    with pytest.raises(ValueError):
        parse_weight("0")
    with pytest.raises(ValueError):
        parse_weight("fifty")


def test_calculate_feed():
    # Test correct math for each breed
    assert calculate_feed(100, "cattle") == 3.0
    assert calculate_feed(50, "sheep") == 1.25
    assert calculate_feed(40.5, "goat") == 1.21

    # Test invalid breed
    with pytest.raises(ValueError):
        calculate_feed(100, "lion")


def test_format_report():
    # Test string formatting
    report = format_report("goat", 40.5, 1.21)
    assert "Species: Goat" in report
    assert "Body Weight: 40.5 kg" in report
    assert "Daily Feed Requirement: 1.21 kg" in report
    assert "ARCN Livestock Clinic" in report
