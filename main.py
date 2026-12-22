import argparse
from pathlib import Path
from reread.epub_parser import find_package_path, read_epub_container, read_epub_package, read_package_manifest, read_package_spine, resolve_resource_path, read_document_text

def main() -> None:
    """Recibe la ruta del EPUB y muestra un fragmento del documento"""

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

    container_xml = read_epub_container(book_path)

    package_path = find_package_path(container_xml)

    package_content = read_epub_package(book_path, package_path)
    
    resources = read_package_manifest(package_content)
    resource_ids = read_package_spine(package_content)

    resource_id = resource_ids[1]
    resource_path = resources[resource_id]
    document_path = resolve_resource_path(package_path, resource_path)

    document_text = read_document_text(book_path, document_path)
    print(document_text[:500])

if __name__ == "__main__":
    main()