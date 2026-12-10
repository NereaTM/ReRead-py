from pathlib import Path

from reread.epub_parser import list_epub_files


def main() -> None:
    epub_path = Path("data/Trono_de_cristal_Sarah_J_Maas.epub")
    files = list_epub_files(epub_path)

    for file_name in files:
        print(file_name)


if __name__ == "__main__":
    main()