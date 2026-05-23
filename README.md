# desarrollado por: Juan Manuel Ruiz Rivera
# Organizador de Archivos

Este repositorio contiene un script en Python para organizar automáticamente los archivos de la carpeta `D:\descargar`.

## Archivo principal

- `organizador_descargas.py`: script que clasifica archivos por tipo y los mueve a subcarpetas en la carpeta de Descargas.

## Qué hace

El script:

- identifica la categoría de cada archivo según su extensión
- mueve imágenes a `Imágenes`
- mueve vídeos a `Vídeos`
- mueve música a `Música`
- mueve ejecutables a `Ejecutables`
- mueve archivos comprimidos a `Comprimidos`
- mueve documentos a `Documentos`
- mueve código a `Código`
- mueve otras extensiones a `Otros`
- mueve carpetas a `Carpetas`
- evita sobrescribir archivos duplicados agregando sufijos como `(1)`

## Uso

1. Coloca el script en el repositorio.
2. Ejecuta:

```bash
python organizador_descargas.py
```

3. El script organizará los archivos dentro de `D:\descargar`.

## Nota

Asegúrate de que la carpeta `D:\descargar` exista y tenga archivos o carpetas para ordenar.
