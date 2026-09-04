import csv
import pathlib


def read_csv_chunk(
    file_path: str | pathlib.Path, offset: int = 0, chunk_size: int = 2
) -> tuple[list[dict[str, str]], int]:

    with open(file_path, "r", encoding="utf-8", newline="") as f:
        header_line = f.readline()
        headers = next(csv.reader([header_line]))

        if offset > 0:
            f.seek(offset)

        reader = csv.reader(f)

        data = []

        for _ in range(chunk_size):
            try:
                values: list[str] = next(reader)
            except StopIteration:
                break

            row_dict = dict(zip(headers, values))
            data.append(row_dict)

        new_offset = f.tell()

        return data, new_offset
