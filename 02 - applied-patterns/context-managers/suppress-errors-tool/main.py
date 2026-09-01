
class SuppressErrors:

    def __init__(self, *exceptions) -> None:
        self.exceptions = exceptions

    def __enter__(self):
        return self.exceptions

    def __exit__(self, exc_type, exc_val, exc_tb):

        return exc_type is not None and issubclass(exc_type, self.exceptions)



