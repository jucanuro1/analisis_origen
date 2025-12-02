import pandas as pd
import re

def limpiar_numero(x):
    if pd.isna(x):
        return ""
    x = str(x).strip()

    # Eliminar notación científica tipo: 6.62530397E+08
    if "e" in x.lower():
        try:
            x = "{:.0f}".format(float(x))
        except:
            pass

    # Eliminar espacios, guiones, paréntesis, +34, etc.
    x = re.sub(r"[^\d]", "", x)

    return x


def cruzar_origen_destino(df_destino, origenes_dict):

    # -------------------------------------------------------------------------
    # 1. Normalizar columna del destino
    # -------------------------------------------------------------------------
    if "celular" not in df_destino.columns:
        raise Exception("❌ La columna 'celular' no existe en el destino.")

    df_destino["telefono_normalizado"] = df_destino["celular"].apply(limpiar_numero)

    # -------------------------------------------------------------------------
    # 2. Unir TODOS los orígenes
    # -------------------------------------------------------------------------
    df_origen_total = []

    for archivo, df in origenes_dict.items():

        if "phone_number" not in df.columns:
            print(f"⚠️ {archivo} no tiene columna phone_number. Saltando.")
            continue

        df_temp = df.copy()
        df_temp["telefono_normalizado"] = df_temp["phone_number"].apply(limpiar_numero)
        df_temp["archivo_origen"] = archivo

        df_origen_total.append(df_temp)

    if not df_origen_total:
        raise Exception("❌ No se encontró ningún archivo origen válido.")

    df_origen_total = pd.concat(df_origen_total, ignore_index=True)

    # -------------------------------------------------------------------------
    # 3. Merge
    # -------------------------------------------------------------------------
    df_final = df_destino.merge(
        df_origen_total[["telefono_normalizado", "archivo_origen"]],
        on="telefono_normalizado",
        how="left"
    )

    # -------------------------------------------------------------------------
    # 4. Resultado
    # -------------------------------------------------------------------------
    df_final.rename(columns={"archivo_origen": "Origen"}, inplace=True)

    return df_final
