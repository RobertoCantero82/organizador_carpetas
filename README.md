```
██████╗  ██████╗
██╔══██╗██╔════╝
██████╔╝██║
██╔══██╗██║
██║  ██║╚██████╗
╚═╝  ╚═╝ ╚═════╝
  by Roberto Cantero
```

# Organizador de Carpetas para Windows

Herramienta para organizar automáticamente los archivos de una carpeta en subcarpetas según su tipo. No necesitas instalar nada.

---

## Descarga y uso

1. Ve a la sección [Releases](../../releases) y descarga `organizar.exe`
2. Haz doble clic en el archivo o ejecútalo desde la terminal
3. Introduce la ruta de la carpeta que quieres organizar y confirma

```
=========================================
   Organizador de Carpetas para Windows
=========================================

Introduce la ruta de la carpeta a organizar: C:\Users\TuUsuario\Desktop\Descargas

Ruta seleccionada: C:\Users\TuUsuario\Desktop\Descargas
Confirmas que quieres organizar esta carpeta? (s/n): s

Iniciando organizacion...

  informe.pdf       ->  Documentos/
  foto_verano.jpg   ->  Imagenes/
  cancion.mp3       ->  Audio/
  instalador.exe    ->  Software/

--- Resumen ---
  Documentos: 1 archivo(s)
  Imagenes: 1 archivo(s)
  Audio: 1 archivo(s)
  Software: 1 archivo(s)

Organizacion completada.
```

---

## Categorías

| Carpeta | Extensiones |
|---|---|
| Documentos | `.doc` `.docx` `.txt` `.pdf` `.xls` `.xlsx` `.ppt` `.pptx` `.odt` `.ods` `.csv` |
| Imagenes | `.jpg` `.jpeg` `.png` `.svg` `.gif` `.bmp` `.webp` `.ico` `.tiff` `.raw` |
| Videos | `.mp4` `.avi` `.mov` `.mkv` `.wmv` `.flv` `.webm` `.m4v` |
| Audio | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.wma` `.m4a` |
| Software | `.exe` `.msi` `.py` `.ipynb` `.zip` `.rar` `.7z` `.iso` `.bat` `.sh` |
| Otros | El resto de archivos |

---

## Aviso

El programa **mueve** los archivos, no los copia. Asegúrate de tener una copia de seguridad si lo necesitas.

---

## Para desarrolladores

Si prefieres usar el script directamente:

```bash
python organizar.py
```

O compilarlo tú mismo:

```bash
pip install pyinstaller
pyinstaller --onefile organizar.py
```

---

## Licencia

MIT
