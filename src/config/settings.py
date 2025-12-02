from pathlib import Path

# --- RUTAS WINDOWS EN RAW STRING (NO DARÁN ERROR) ---
RUTA_ORIGEN_WINDOWS = r"C:\Users\midas_analista\Desktop\analisisdatos\Base Datos Origen"
RUTA_DESTINO_WINDOWS = r"C:\Users\midas_analista\Desktop\analisisdatos\Base Datos Destino"


# === CONVERSOR WINDOWS → WSL ===
def convertir_a_wsl(ruta_windows: str) -> Path:
    ruta_windows = ruta_windows.replace("\\", "/")   # C:/Users/...
    unidad = ruta_windows[0].lower()                 # c
    cuerpo = ruta_windows[2:]                        # /Users/...
    return Path(f"/mnt/{unidad}/{cuerpo}")


# === RUTAS FINALES QUE USARÁ EL SCRIPT ===
ORIGIN_ROOT = convertir_a_wsl(RUTA_ORIGEN_WINDOWS)
DESTINATION_ROOT = convertir_a_wsl(RUTA_DESTINO_WINDOWS)

COLUMN_DESTINO = "celular"

LOG_FILE = "log_proceso.txt"
