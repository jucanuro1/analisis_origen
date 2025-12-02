import pandas as pd

def leer_archivo(path_archivo):
    """
    Lee un archivo xlsx/xls/csv y devuelve un DataFrame o None si falla.
    """
    try:
        if str(path_archivo).endswith(".csv"):
            df = pd.read_csv(path_archivo, dtype=str)
        else:
            df = pd.read_excel(path_archivo, dtype=str)
        return df
    except Exception as e:
        print(f"[ERROR] No se pudo leer {path_archivo}: {e}")
        return None


def buscar_numero_en_archivo(path_archivo, numero_normalizado):
    """
    Busca un número normalizado dentro de un archivo.
    Retorna True si lo encuentra en cualquier columna.
    """
    df = leer_archivo(path_archivo)
    if df is None:
        return False

    numero_str = str(numero_normalizado)

    try:
        for col in df.columns:
            # Convertimos toda la columna a string
            serie = df[col].astype(str)

            # Buscamos coincidencia exacta o parcial
            if serie.str.contains(numero_str, regex=False).any():
                return True

    except Exception as e:
        print(f"[ERROR] No se pudo buscar en el archivo {path_archivo}: {e}")
        return False

    return False
