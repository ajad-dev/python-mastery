import functools
import time


def time_it(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start: float = time.perf_counter()
        result = func(*args, **kwargs)
        end: float = time.perf_counter()
        duration: float = end - start
        print(f"[{func.__name__}] executed in {duration:.4f} seconds")
        return result

    return wrapper

