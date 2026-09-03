import functools
import time


def retry_with_backoff(max_attempts: int = 3, initial_delay: float = 1.0, backoff_factor: float = 2.0):

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            current_delay: float = initial_delay

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:

                    if attempt == max_attempts:
                        raise
                    else:
                        print(f"Attempt {attempt} failed: {e}. Retrying in {current_delay}s...")
                        time.sleep(current_delay)
                        current_delay *= backoff_factor

        return wrapper

    return decorator

