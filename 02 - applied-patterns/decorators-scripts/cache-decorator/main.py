import functools


def memoize(func):
    cache_data = {}

    @functools.wraps(func)
    def wrapper(*args):

        if args in cache_data:
            return cache_data[args]

        result = func(*args)
        cache_data[args] = result
        return result

    return wrapper
