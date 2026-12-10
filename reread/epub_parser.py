from pathlib import Path
from zipfile import ZipFile


def list_epub_files(epub_path: Path) -> list[str]:
    with ZipFile(epub_path, "r") as epub:
        return epub.namelist()