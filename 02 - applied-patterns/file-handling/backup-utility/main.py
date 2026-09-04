import datetime
import pathlib
import zipfile


def create_backup(
        source_dir: str | pathlib.Path,
        backup_dir: str | pathlib.Path
        ) -> pathlib.Path:

    pathlib_source = pathlib.Path(source_dir)
    pathlib_backup = pathlib.Path(backup_dir)


    timestamp: str = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")  # noqa: DTZ005


    archive_path: pathlib.Path = pathlib_backup / f"backup_{timestamp}.zip"

    pathlib_backup.mkdir(parents=True ,exist_ok=True)


    with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:

        for item in pathlib_source.rglob('*'):
            if item.is_file():
                relative_path = item.relative_to(pathlib_source)
                zipf.write(filename=item, arcname=relative_path)

    return archive_path
