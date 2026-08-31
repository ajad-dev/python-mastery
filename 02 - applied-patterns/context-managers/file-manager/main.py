import os
from io import TextIOWrapper


class AtomicWriter:

    def __init__(self, file_path) -> None:
        self.file_path = file_path
        self.temp_path = file_path + ".tmp"

    def __enter__(self) -> TextIOWrapper:
        self.file_obj: TextIOWrapper = open(self.temp_path, "w")
        return self.file_obj

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.file_obj.close()

        if exc_type is None:
            os.replace(self.temp_path, self.file_path)
        else:
            os.remove(self.temp_path)
