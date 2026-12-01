"""Create and find users."""
from utils import make_id, normalize_email

_users = {}


def create_user(name, email):
    """Create a user and return it."""
    user = {"id": make_id("user", len(_users) + 1), "name": name, "email": normalize_email(email)}
    _users[user["id"]] = user
    return user


def get_user(user_id):
    """Return the user with this id, or None."""
    return _users.get(user_id)


def delete_user(user_id):
    """Remove the user with this id and return it, or None if there is no such user."""
    return _users.pop(user_id, None)
