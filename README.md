# ReRead

Asistente de lectura en desarrollo con Python. Actualmente extrae el texto de los documentos de un EPUB en orden de lectura y muestra su ruta y número de caracteres.

## Ejecutar

Requisitos: Python 3.13 y uv.

```bash
uv sync --locked
uv run python main.py "data/book.epub"
```

`uv sync --locked` crea o reconstruye el entorno `.venv`.

Sustituye la ruta por la de tu EPUB. Los libros y la carpeta `data/` están excluidos de Git.

Para consultar la ayuda:

```bash
uv run python main.py --help
```

## Limitaciones

No realiza OCR ni conserva el formato original. Los documentos con solo imágenes pueden devolver texto vacío. Todavía no incluye tests automatizados ni funcionalidades con LLM.