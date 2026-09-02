import functools
import warnings


def deprecated(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        warnings.warn(
            message=f"Call to deprecated function {func.__name__}.",
            category=DeprecationWarning,
            stacklevel=2,
        )
        result = func(*args, **kwargs)
        return result

    return wrapper
