import os


class TempFile:

    def __init__(self, file_path: str) -> None:
        self.file_path: str = file_path

    def __enter__(self) -> str:
        return self.file_path

    def __exit__(self, exc_type, exc_val, exe_tb) -> None:

        if os.path.exists(self.file_path):
            os.remove(self.file_path)
