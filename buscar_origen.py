# buscar_origen.py
from pathlib import Path
import pandas as pd
import re
from src.config.settings import ORIGIN_ROOT, DESTINATION_ROOT
from src.mapeo import construir_mapa_origen, limpiar_telefono


print("\n======= INICIANDO PROCESO =======")

# 1) Construir el mapa origen
print("[INFO] Construyendo mapa robusto del origen…")
mapa_origen = construir_mapa_origen(ORIGIN_ROOT)
print("[INFO] Mapa construido con éxito.\n")

# 2) Procesar archivos destino
destinos = list(DESTINATION_ROOT.glob("*.xlsx"))
print(f"[INFO] Archivos destino encontrados: {len(destinos)}\n")

resultados = []

for archivo in destinos:
    if archivo.name.startswith("~$"):
        continue

    print(f"[INFO] Procesando archivo destino: {archivo.name}")

    try:
        df = pd.read_excel(archivo, dtype=str)
    except Exception as e:
        print(f"[ERROR] No se pudo leer {archivo.name}: {e}")
        continue

    columnas_norm = [c.lower().strip() for c in df.columns]

    if "celular" not in columnas_norm:
        print(f"[WARNING] El archivo {archivo.name} NO tiene columna 'celular'\n")
        continue

    col_cel = df.columns[columnas_norm.index("celular")]

    df["TelefonoLimpio"] = df[col_cel].astype(str).apply(limpiar_telefono)

    # Resolver origen del teléfono
    def buscar_origen(tel):
        if not tel:
            return "NO_ENCONTRADO"

        # Búsqueda exacta
        if tel in mapa_origen:
            return mapa_origen[tel]

        # Búsqueda por substring (por si aparece dentro de texto)
        for key in mapa_origen:
            if tel in key or key in tel:
                return mapa_origen[key]

        return "NO_ENCONTRADO"

    df["Origen"] = df["TelefonoLimpio"].apply(buscar_origen)
    df["ArchivoDestino"] = archivo.name

    resultados.append(df)

# 3) Unir todo
if resultados:
    reporte_final = pd.concat(resultados, ignore_index=True)
else:
    reporte_final = pd.DataFrame()

# 4) Guardar reporte final en DESCARGAS para evitar duplicación
ruta_descargas = Path("/mnt/c/Users/midas_analista/Downloads/Reporte_Final.xlsx")

# Quitar espacios y dejar limpio
for col in reporte_final.columns:
    if reporte_final[col].dtype == "object":
        reporte_final[col] = reporte_final[col].astype(str).str.strip()

reporte_final.to_excel(ruta_descargas, index=False)

print("\n======= REPORTE GENERADO =======")
print(f"[OK] Archivo listo en: {ruta_descargas}")
print(f"[INFO] Registros totales procesados: {len(reporte_final)}")
print("=================================\n")
