import functools


def requires_role(role: str):

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            user: dict | None = kwargs.get("user")

            if user is None:
                raise PermissionError(f"Access denied. Requires {role} role.")

            if not user.get("role") == role:
                raise PermissionError(f"Access denied. Requires {role} role.")

            result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator
