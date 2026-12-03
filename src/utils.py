"""Small helpers shared by the services."""


def normalize_email(address):
    """Return the email address trimmed and lower-cased."""
    return address.strip().lower()


def format_amount(amount):
    """Format a money amount with two decimals."""
    return f"{amount:.2f}"


def make_id(prefix, number):
    """Build an id such as 'user-1'."""
    return f"{prefix}-{number}"
