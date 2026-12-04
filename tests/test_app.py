from app import run


def test_run_returns_confirmation_message():
    """run creates Ann, charges her 12.5 and returns the confirmation text."""
    assert run() == "To ann@example.com: we received 12.50"
