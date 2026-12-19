import os
import shutil
import csv
from datetime import datetime

CARPETA_OBJETIVO = "./archivos_prueba"
ARCHIVO_LOG = "registro_movimientos.csv"

CATEGORIAS = {
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx"],
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    "Codigo": [".py", ".c", ".cpp", ".html", ".css", ".js"]
}

def obtener_categoria(extension):
    ext = extension.lower()
    for categoria, extensiones in CATEGORIAS.items():
        if ext in extensiones:
            return categoria
    return "Otros"

def registrar_movimiento(archivo, origen, destino, categoria):
    existe = os.path.isfile(ARCHIVO_LOG)
    with open(ARCHIVO_LOG, mode="a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        if not existe:
            escritor.writerow(["Fecha_Hora", "Archivo", "Categoria", "Origen", "Destino"])
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        escritor.writerow([fecha, archivo, categoria, origen, destino])

def organizar_carpeta(ruta):
    if not os.path.exists(ruta):
        os.makedirs(ruta)
        print(f"Carpeta creada: {ruta}. Agrega archivos de prueba y vuelve a ejecutar.")
        return

    movidos = 0
    for elemento in os.listdir(ruta):
        ruta_completa = os.path.join(ruta, elemento)
        if os.path.isfile(ruta_completa):
            _, extension = os.path.splitext(elemento)
            categoria = obtener_categoria(extension)
            carpeta_destino = os.path.join(ruta, categoria)
            os.makedirs(carpeta_destino, exist_ok=True)
            destino_final = os.path.join(carpeta_destino, elemento)
            shutil.move(ruta_completa, destino_final)
            registrar_movimiento(elemento, ruta_completa, destino_final, categoria)
            movidos += 1

    print(f"Proceso completado. Archivos organizados: {movidos}")

if __name__ == "__main__":
    organizar_carpeta(CARPETA_OBJETIVO)