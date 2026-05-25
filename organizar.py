import os
import shutil
import time

CATEGORIAS = {
    "Documentos": ('.doc', '.docx', '.txt', '.pdf', '.xls', '.ppt', '.xlsx', '.pptx', '.odt', '.ods', '.csv'),
    "Imagenes":   ('.jpg', '.jpeg', '.png', '.svg', '.gif', '.bmp', '.webp', '.ico', '.tiff', '.raw'),
    "Videos":     ('.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm', '.m4v'),
    "Audio":      ('.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'),
    "Software":   ('.exe', '.msi', '.py', '.ipynb', '.zip', '.rar', '.7z', '.iso', '.bat', '.sh'),
    "Otros":      None,
}


def categorizar(extension):
    for carpeta, extensiones in CATEGORIAS.items():
        if extensiones and extension.lower() in extensiones:
            return carpeta
    return "Otros"


def crear_carpetas(ruta):
    for carpeta in CATEGORIAS:
        os.makedirs(os.path.join(ruta, carpeta), exist_ok=True)


def organizar(ruta):
    archivos = [f for f in os.listdir(ruta) if os.path.isfile(os.path.join(ruta, f))]

    if not archivos:
        print("No se encontraron archivos para organizar.")
        return

    print(f"\nSe van a organizar {len(archivos)} archivo(s):\n")
    resumen = {cat: 0 for cat in CATEGORIAS}

    crear_carpetas(ruta)

    for archivo in archivos:
        ruta_origen = os.path.join(ruta, archivo)
        extension = os.path.splitext(archivo)[1]
        categoria = categorizar(extension)
        ruta_destino = os.path.join(ruta, categoria, archivo)

        shutil.move(ruta_origen, ruta_destino)
        resumen[categoria] += 1
        print(f"  {archivo}  ->  {categoria}/")
        time.sleep(0.1)

    print("\n--- Resumen ---")
    for cat, cantidad in resumen.items():
        if cantidad > 0:
            print(f"  {cat}: {cantidad} archivo(s)")
    print("\nOrganizacion completada.")


BANNER = """
██████╗  ██████╗
██╔══██╗██╔════╝
██████╔╝██║
██╔══██╗██║
██║  ██║╚██████╗
╚═╝  ╚═╝ ╚═════╝
  by Roberto Cantero

  Organizador de Carpetas para Windows
"""


def main():
    print(BANNER)

    ruta = input("Introduce la ruta de la carpeta a organizar: ").strip().strip('"')

    if not os.path.isdir(ruta):
        print(f"\nError: la ruta '{ruta}' no existe o no es una carpeta valida.")
        return

    print(f"\nRuta seleccionada: {ruta}")
    confirmacion = input("Confirmas que quieres organizar esta carpeta? (s/n): ").strip().lower()

    if confirmacion != 's':
        print("Operacion cancelada.")
        return

    print("\nIniciando organizacion...")
    time.sleep(0.5)
    organizar(ruta)


if __name__ == '__main__':
    main()
