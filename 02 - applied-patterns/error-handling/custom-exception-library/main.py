class BaseAPIError(Exception):

    def __init__(
            self,
            message: str,
            status_code: int = 500,
            payload: dict | None = None
            ) -> None:

        super().__init__(message)

        self.status_code: int = status_code
        self.payload = payload


class NotFoundError(BaseAPIError):

    def __init__(
            self,
            resource: str
            ) -> None:

        super().__init__(
            message = f"{resource} not found on the server.",
            status_code=404
            )

class ValidationError(BaseAPIError):

    def __init__(
            self,
            message: str,
            invalid_fields: dict
            ) -> None:

        super().__init__(
            message=message,
            status_code=422,
            payload=invalid_fields
                         )
