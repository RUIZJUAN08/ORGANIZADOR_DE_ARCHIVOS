import os
import shutil
from pathlib import Path


def obtener_categoria(ext: str) -> str:
    """Devuelve la categoría de archivos según su extensión."""
    # Convertimos la extensión a minúsculas para que la comparación no dependa de mayúsculas y evitar errores.
    ext = ext.lower()

    # Diccionario de categorías con extensiones permitidas para cada una.
    categorias = {
        "Documentos": {"pdf", "doc", "docx", "txt", "rtf", "odt", "xls", "xlsx", "ppt", "pptx", "csv"},
        "Imágenes": {"jpg", "jpeg", "png", "gif", "bmp", "tiff", "svg", "webp"},
        "Vídeos": {"mp4", "mkv", "avi", "mov", "wmv", "flv", "webm"},
        "Música": {"mp3", "wav", "aac", "flac", "ogg", "m4a"},
        "Ejecutables": {"exe", "msi", "bat", "cmd", "ps1"},
        "Comprimidos": {"zip", "rar", "7z", "tar", "gz", "bz2", "iso"},
        "Instaladores": {"apk"},
        "Fuentes": {"ttf", "otf", "woff", "woff2"},
        "Código": {"py", "js", "ts", "java", "cs", "cpp", "c", "h", "html", "css", "json", "xml", "yml", "yaml", "md"},
        "PDFs": {"pdf"},
    }

    # Buscar la categoría correspondiente a la extensión.
    for categoria, extensiones in categorias.items():
        if ext in extensiones:
            return categoria

    # Si no encuentra la extensión en ninguna categoría, devuelve "Otros".
    return "Otros"


def mover_ruta(origen: Path, destino: Path) -> None:
    """Mueve un archivo o carpeta a la ruta de destino, evitando sobrescribir."""
    # Crea la carpeta de destino si no existe.
    destino.mkdir(parents=True, exist_ok=True)
    objetivo = destino / origen.name

    # Si ya existe un archivo con el mismo nombre, agrega un sufijo numerado.
    if objetivo.exists():
        base = origen.stem
        sufijo = 1
        while True:
            nuevo_nombre = f"{base} ({sufijo}){origen.suffix}"
            objetivo = destino / nuevo_nombre
            if not objetivo.exists():
                break
            sufijo += 1

    # Mueve el archivo o carpeta a su ubicación final.
    shutil.move(str(origen), str(objetivo))


def organizar_descargas(ruta_descargas: str) -> None:
    """Organiza los elementos en la carpeta de descargas en subcarpetas por tipo."""
    carpeta_descargas = Path(ruta_descargas)

    # Verifica que la carpeta de descargas exista y sea un directorio.
    if not carpeta_descargas.exists() or not carpeta_descargas.is_dir():
        raise FileNotFoundError(f"La carpeta de descargas no existe: {ruta_descargas}")

    # Recorre todos los elementos dentro de la carpeta de descargas.
    for entrada in carpeta_descargas.iterdir():
        # Ignora archivos o carpetas ocultas que comienzan con punto.
        if entrada.name.startswith("."):
            continue

        # Si es una carpeta, se mueve a la carpeta "Carpetas".
        if entrada.is_dir():
            carpeta_destino = carpeta_descargas / "Carpetas"
            mover_ruta(entrada, carpeta_destino)
            print(f"Movido directorio: {entrada.name} -> Carpetas")
            continue

        # Si es un archivo, determina su categoría según la extensión.
        if entrada.is_file():
            extension = entrada.suffix[1:] if entrada.suffix else ""
            categoria = obtener_categoria(extension)
            carpeta_destino = carpeta_descargas / categoria
            mover_ruta(entrada, carpeta_destino)
            print(f"Movido archivo: {entrada.name} -> {categoria}")

    print("Organización completa.")


if __name__ == "__main__":
    # Ruta de la carpeta Descargas en D:
    ruta_descargas = r"D:\descargar"
    organizar_descargas(ruta_descargas)

