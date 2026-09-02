import functools
import time


def rate_limit(max_calls: int, period: float):

    def decorator(func):

        timestamps: list[float] = []

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            now: float = time.time()

            timestamps[:] = [t for t in timestamps if t > (now - period)]

            if len(timestamps) >= max_calls:
                raise RuntimeError("Rate limit exceeded. Try again later.")

            timestamps.append(now)
            result = func(*args, **kwargs)
            return result

        return wrapper
    return decorator
