import shutil
import pathlib
import collections


CATEGORY_MAP = {
    "Images": {".jpg", ".jpeg", ".png", ".gif"},
    "Documents": {".pdf", ".docx", ".txt", ".md"},
    "Code": {".py", ".js", ".html", ".css", ".json"},
}

def get_category(extension: str) -> str:

    for key, value in CATEGORY_MAP.items():
        if extension in value:
            return key

    return "Others"

def organize_directory(directory_path: str | pathlib.Path) -> dict:

    base_dir = pathlib.Path(directory_path)
    move_counts = collections.defaultdict(int)

    for item in base_dir.iterdir():

        if item.is_dir():
            continue

        ext: str = item.suffix.lower()
        category: str = get_category(ext)

        target_dir: pathlib.Path = base_dir / category
        destination: pathlib.Path = target_dir / item.name
        target_dir.mkdir(exist_ok=True)

        shutil.move(src=item, dst=destination)
        move_counts[category] += 1


    return dict(move_counts)
