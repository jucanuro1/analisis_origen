import os
import pandas as pd
from pathlib import Path
from src.utils.logger import configurar_logs


def cargar_archivos_destino(ruta_destino):
    """
    Carga todos los archivos Excel o CSV desde la carpeta destino y devuelve una lista de DataFrames.
    """

    ruta_destino = Path(ruta_destino)

    if not ruta_destino.exists():
        raise FileNotFoundError(f"La ruta destino no existe: {ruta_destino}")

    archivos = [
        f for f in os.listdir(ruta_destino)
        if f.lower().endswith((".xlsx", ".xls", ".csv"))
    ]

    dataframes = []

    for archivo in archivos:
        archivo_path = ruta_destino / archivo

        if archivo_path.suffix.lower() == ".csv":
            df = pd.read_csv(archivo_path)
        else:
            df = pd.read_excel(archivo_path)

        dataframes.append(df)

    return dataframes
