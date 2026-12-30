import argparse
from pathlib import Path

from reread.epub_parser import read_epub_documents


def main() -> None:
    """Recibe la ruta del EPUB y muestra la longitud de texto de cada documento"""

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
    documents = read_epub_documents(book_path)

    for document in documents:
        print(f"{document['path']}: {len(document['text'])} caracteres")


if __name__ == "__main__":
    main()
