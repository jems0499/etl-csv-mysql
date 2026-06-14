"""
Transform: limpieza, validación y deduplicación de los datos.
"""

import re
import pandas as pd


# Clave compuesta usada para detectar duplicados.
# Dos registros con la misma combinación se consideran el mismo.
CLAVE_DEDUP = ["num_cuenta", "email"]

PATRON_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _limpiar_texto(serie: pd.Series) -> pd.Series:
    """Quita espacios sobrantes y normaliza a texto."""
    return (
        serie.astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .replace({"nan": None, "None": None, "": None})
    )


def transformar(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia y deduplica el DataFrame.

    Pasos:
      1. Normaliza columnas de texto.
      2. Pasa los emails a minúsculas y marca los inválidos.
      3. Elimina filas sin clave y duplicados según CLAVE_DEDUP.

    Args:
        df: DataFrame crudo proveniente de extract.

    Returns:
        DataFrame limpio y sin duplicados.
    """
    inicial = len(df)

    # 1. Limpieza de texto en todas las columnas tipo objeto.
    for col in df.select_dtypes(include="object").columns:
        df[col] = _limpiar_texto(df[col])

    # 2. Normalizar email y validar formato.
    if "email" in df.columns:
        df["email"] = df["email"].str.lower()
        invalidos = df["email"].notna() & ~df["email"].str.match(PATRON_EMAIL)
        if invalidos.any():
            print(f"  Emails con formato inválido: {invalidos.sum()} (se conservan, marcar aparte si se requiere)")

    # 3. Descartar filas sin clave de deduplicación.
    claves_presentes = [c for c in CLAVE_DEDUP if c in df.columns]
    if claves_presentes:
        df = df.dropna(subset=claves_presentes, how="all")
        df = df.drop_duplicates(subset=claves_presentes, keep="first")

    final = len(df)
    print(f"  Registros: {inicial} -> {final} (eliminados {inicial - final})")
    return df.reset_index(drop=True)
