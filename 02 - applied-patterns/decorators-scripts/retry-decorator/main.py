import functools
import time


def retry(max_attempts=3, delay=1):

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    result = func(*args, **kwargs)
                    return result
                except Exception as e:


                    if attempt == max_attempts:
                        raise

                    else:
                        print(f"Attempt {attempt} failed: {e}. Retrying in {delay}s...")
                        time.sleep(delay)



