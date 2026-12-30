from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree
import posixpath


def list_epub_files(epub_path: Path) -> list[str]:
    """Lista los archivos internos del EPUB"""

    with ZipFile(epub_path, "r") as epub:
        return epub.namelist()


def read_epub_container(epub_path: Path) -> str:
    """Lee container.xml y devuelve su contenido como texto"""

    with ZipFile(epub_path, "r") as epub:
        content = epub.read("META-INF/container.xml")
        return content.decode("utf-8")


def find_package_path(container_xml: str) -> str:
    """Obtiene del XML del contenedor la ruta interna del OPF"""

    root = ElementTree.fromstring(container_xml)
    namespace = {"container": "urn:oasis:names:tc:opendocument:xmlns:container"}

    rootfile = root.find("container:rootfiles/container:rootfile", namespace)

    if rootfile is None:
        raise ValueError("EPUB package reference not found")

    return rootfile.attrib["full-path"]


def read_epub_package(epub_path: Path, package_path: str) -> bytes:
    """Lee el OPF dentro del EPUB y devuelve sus bytes"""

    with ZipFile(epub_path, "r") as epub:
        return epub.read(package_path)


def read_package_manifest(package_content: bytes) -> dict[str, str]:
    """Relaciona los identificadores del manifest con sus rutas"""

    root = ElementTree.fromstring(package_content)
    namespace = {"opf": "http://www.idpf.org/2007/opf"}

    manifest = root.find("opf:manifest", namespace)

    if manifest is None:
        raise ValueError("EPUB manifest not found")

    resources = {}

    for item in manifest.findall("opf:item", namespace):
        resource_id = item.attrib["id"]
        resource_path = item.attrib["href"]
        resources[resource_id] = resource_path

    return resources


def read_package_spine(package_content: bytes) -> list[str]:
    """Obtiene los identificadores de los documentos en orden de lectura"""

    root = ElementTree.fromstring(package_content)
    namespace = {"opf": "http://www.idpf.org/2007/opf"}

    spine = root.find("opf:spine", namespace)

    if spine is None:
        raise ValueError("EPUB spine not found")

    resource_ids = []

    for itemref in spine.findall("opf:itemref", namespace):
        resource_ids.append(itemref.attrib["idref"])

    return resource_ids


def read_document_text(epub_path: Path, document_path: str) -> str:
    """Extrae texto del cuerpo XHTML; puede devolver texto vacío"""

    with ZipFile(epub_path, "r") as epub:
        document_content = epub.read(document_path)

    root = ElementTree.fromstring(document_content)
    namespace = {"xhtml": "http://www.w3.org/1999/xhtml"}

    body = root.find("xhtml:body", namespace)

    if body is None:
        raise ValueError("XHTML body not found")

    text = " ".join(body.itertext())
    return text.strip()


def resolve_resource_path(package_path: str, resource_path: str) -> str:
    """Resuelve la ruta de un recurso respecto a la carpeta del OPF"""

    package_directory = posixpath.dirname(package_path)
    combined_path = posixpath.join(package_directory, resource_path)
    return posixpath.normpath(combined_path)


def read_epub_documents(epub_path: Path) -> list[dict[str, str]]:
    """Obtiene los documentos del EPUB con su referencia y texto en orden"""

    container_xml = read_epub_container(epub_path)
    package_path = find_package_path(container_xml)
    package_content = read_epub_package(epub_path, package_path)
    
    ncx_reference = find_ncx_path(package_content)
    ncx_path = resolve_resource_path(package_path, ncx_reference)

    with ZipFile(epub_path, "r") as epub:
        ncx_content = epub.read(ncx_path)

    # Topado a 1500
    print(ncx_content.decode("utf-8")[:1500])

    resources = read_package_manifest(package_content)
    resource_ids = read_package_spine(package_content)

    documents = []

    for resource_id in resource_ids:
        resource_path = resources[resource_id]
        document_path = resolve_resource_path(package_path, resource_path)
        document_text = read_document_text(epub_path, document_path)

        document = {
            "resource_id": resource_id,
            "path": document_path,
            "text": document_text,
        }
        documents.append(document)

    return documents


def find_ncx_path(package_content: bytes) -> str:
    """Obtiene la ruta relativa de la tabla de contenidos NCX"""

    root = ElementTree.fromstring(package_content)
    namespace = {"opf": "http://www.idpf.org/2007/opf"}

    for item in root.findall("opf:manifest/opf:item", namespace):
        if item.get("media-type") == "application/x-dtbncx+xml":
            resource_path = item.get("href")

            if not resource_path:
                raise ValueError("La referencia NCX no contiene una ruta")

            return resource_path

    raise ValueError("No se encontró una tabla de contenidos NCX")