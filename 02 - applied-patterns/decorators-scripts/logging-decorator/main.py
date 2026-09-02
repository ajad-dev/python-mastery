import functools
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger: logging.Logger = logging.getLogger(__name__)

def audit_log(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        logger.info(f"Executing {func.__name__} with args={args} kwargs={kwargs}")

        try:
            result = func(*args, **kwargs)
            logger.info(f"{func.__name__} returned {result}")
            return result
        except Exception as e:
            logger.error(f"{func.__name__} failed with {type(e).__name__}: {e!s}")
            raise

    return wrapper
