# Organizador Automático de Archivos en Python

Automatización desarrollada en Python que clasifica archivos automáticamente según su extensión y genera un registro auditable en formato CSV con fecha, hora y ruta de cada movimiento.

## Problema que resuelve
Elimina la clasificación manual y repetitiva de carpetas saturadas (como Descargas o carpetas compartidas), manteniendo un historial trazable de cada archivo procesado.

## Características
- Clasificación automática por tipo de archivo (`Documentos`, `Imagenes`, `Videos`, `Comprimidos`, `Codigo` y `Otros`).
- Creación dinámica de subcarpetas de destino.
- Generación automática de log en `registro_movimientos.csv`.
- Sin dependencias externas.

## Cómo ejecutarlo
1. Clona este repositorio o descarga `organizador.py`.
2. Coloca archivos de prueba dentro de la carpeta `archivos_prueba`.
3. Ejecuta en consola:
   python organizador.py