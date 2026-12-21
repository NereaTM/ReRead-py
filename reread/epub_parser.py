from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree


def list_epub_files(epub_path: Path) -> list[str]:
    with ZipFile(epub_path, "r") as epub:
        return epub.namelist()

def read_epub_container(epub_path: Path) -> str:
    with ZipFile(epub_path, "r") as epub:
        content = epub.read("META-INF/container.xml")
        return content.decode("utf-8")

def find_package_path(container_xml: str) -> str:
    root = ElementTree.fromstring(container_xml)
    namespace = {"container": "urn:oasis:names:tc:opendocument:xmlns:container"}

    rootfile = root.find("container:rootfiles/container:rootfile", namespace)

    if rootfile is None:
        raise ValueError("EPUB package reference not found")

    return rootfile.attrib["full-path"]

def read_epub_package(epub_path: Path, package_path: str) -> bytes:
    with ZipFile(epub_path, "r") as epub:
        return epub.read(package_path)