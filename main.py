import argparse
from pathlib import Path
from reread.epub_parser import find_package_path, read_epub_container

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Inspect the structure of an EPUB file.",
        epilog='Example: uv run python main.py "data/book.epub"',
    )
    parser.add_argument(
        "epub_path",
        type=Path,
        help="Path to the EPUB file.",
    )
    args = parser.parse_args()

    book_path = args.epub_path

    container = read_epub_container(book_path)
    
    package_path = find_package_path(container)
    print(package_path)

if __name__ == "__main__":
    main()