import logging


class BaseAPIError(Exception):
    def __init__(
        self, message: str, status_code: int = 500, payload: dict | None = None
    ) -> None:

        super().__init__(message)

        self.status_code: int = status_code
        self.payload = payload


class NotFoundError(BaseAPIError):
    def __init__(self, resource: str) -> None:

        super().__init__(
            message=f"{resource} not found on the server.", status_code=404
        )


class ValidationError(BaseAPIError):
    def __init__(self, message: str, invalid_fields: dict) -> None:

        super().__init__(message=message, status_code=422, payload=invalid_fields)



logger: logging.Logger = logging.getLogger(__name__)

def global_exception_handler(exc: Exception) -> dict:

    if isinstance(exc, BaseAPIError):
        logger.warning(f"Client Error [{exc.status_code}]: {exc}")
        return {"error": str(exc), "status_code": exc.status_code, "payload": exc.payload}

    logger.exception("System Crash")
    return {"error": "Internal Server Error", "status_code": 500, "payload": None}
