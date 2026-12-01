from utils import format_percent


def test_format_percent_one_decimal():
    """format_percent shows a rate with one decimal and a percent sign."""
    assert format_percent(12.5) == "12.5%"
    assert format_percent(7) == "7.0%"
