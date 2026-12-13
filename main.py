from pathlib import Path
from reread.epub_parser import find_package_path, read_epub_container

def main() -> None:
    epub_path = Path("data/Trono_de_cristal_Sarah_J_Maas.epub")
    container = read_epub_container(epub_path)
    
    package_path = find_package_path(container)
    print(package_path)

if __name__ == "__main__":
    main()