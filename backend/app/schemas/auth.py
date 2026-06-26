from fastapi_betterauth import User


def user_to_dict(user: User) -> dict:
    """Convert a BetterAuth User to a dict for API responses."""
    return {
        "id": user.id,
        "email": user.email,
        "name": user.name,
        "image": user.image,
    }
