from pathlib import Path
from src.mapeo import construir_mapa_origen
from src.lector_origen import buscar_numero_en_archivo


def obtener_archivos_destino(ruta_destino):
    """Devuelve una lista de archivos Excel válidos."""
    ruta = Path(ruta_destino)
    extensiones = (".xlsx", ".xls", ".csv")

    return [
        f for f in ruta.iterdir()
        if f.is_file() and f.suffix.lower() in extensiones
    ]


def procesar_archivos(archivos_destino, mapa_origen, columna):
    """
    Busca coincidencias entre teléfonos del destino y teléfonos del origen.
    """
    resultados = []

    for archivo in archivos_destino:
        print(f"[INFO] Procesando archivo destino: {archivo}")

        df = None
        try:
            import pandas as pd
            if archivo.suffix.lower() == ".csv":
                df = pd.read_csv(archivo, dtype=str)
            else:
                df = pd.read_excel(archivo, dtype=str)
        except Exception as e:
            print(f"[ERROR] No se pudo leer destino {archivo}: {e}")
            continue

        if columna not in df.columns:
            print(f"[WARNING] La columna {columna} no existe en {archivo}")
            continue

        for i, valor in df[columna].astype(str).items():
            tel = "".join([c for c in valor if c.isdigit()])

            if tel in mapa_origen:
                resultados.append({
                    "telefono": tel,
                    "archivo_origen": mapa_origen[tel],
                    "archivo_destino": str(archivo),
                    "fila": i + 2
                })

    return resultados
