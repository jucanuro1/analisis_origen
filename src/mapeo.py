# mapeo.py
from pathlib import Path
import pandas as pd
import re


def limpiar_telefono(valor: str) -> str:
    """
    Normaliza un teléfono a solo dígitos.
    Elimina espacios, guiones, texto adicional, +51, etc.
    """
    if not isinstance(valor, str):
        valor = str(valor)

    # Quitar todo excepto dígitos
    solo_digitos = re.sub(r"\D", "", valor)

    # Quitar prefijo país +51 si existe
    if solo_digitos.startswith("51") and len(solo_digitos) > 9:
        solo_digitos = solo_digitos[2:]

    # Mantener solo teléfonos razonables (6–20 dígitos)
    if 6 <= len(solo_digitos) <= 20:
        return solo_digitos

    return ""


def construir_mapa_origen(origin_root: Path) -> dict:
    """
    Lee todos los archivos Excel en ORIGIN_ROOT (incluye subcarpetas)
    y construye un mapa { telefono_normalizado: archivo_origen }.
    """
    mapa = {}
    archivos = list(origin_root.rglob("*.xlsx"))

    print(f"[INFO] Archivos origen encontrados: {len(archivos)}")

    for archivo in archivos:
        try:
            df = pd.read_excel(archivo, dtype=str)
        except Exception:
            print(f"[WARNING] No se pudo leer: {archivo.name}")
            continue

        columnas_norm = [c.strip().lower() for c in df.columns]

        if "phone_number" not in columnas_norm:
            continue

        col_tel = df.columns[columnas_norm.index("phone_number")]

        for raw_tel in df[col_tel].astype(str):
            tel = limpiar_telefono(raw_tel)

            if not tel:
                continue

            # Si ya existe preferimos el primer archivo encontrado
            if tel not in mapa:
                mapa[tel] = archivo.name

    print(f"[INFO] Teléfonos indexados en el mapa origen: {len(mapa)}")
    return mapa
