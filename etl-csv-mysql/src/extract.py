"""
Extract: lectura de archivos CSV desde la carpeta data/.

Detecta automáticamente variantes comunes en los nombres de columnas
y unifica todos los archivos en un solo DataFrame.
"""

from pathlib import Path
import pandas as pd


# Mapa de variantes de nombres de columna -> nombre estándar.
# Permite que archivos con encabezados distintos se normalicen igual.
COLUMN_ALIASES = {
    "nombre": "nombre",
    "name": "nombre",
    "cliente": "nombre",
    "correo": "email",
    "email": "email",
    "e-mail": "email",
    "telefono": "telefono",
    "teléfono": "telefono",
    "phone": "telefono",
    "cuenta": "num_cuenta",
    "num_cuenta": "num_cuenta",
    "numero_cuenta": "num_cuenta",
}


def _normalizar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    """Renombra las columnas del DataFrame a nombres estándar."""
    nuevas = {}
    for col in df.columns:
        clave = col.strip().lower()
        nuevas[col] = COLUMN_ALIASES.get(clave, clave)
    return df.rename(columns=nuevas)


def leer_csvs(carpeta: str = "data") -> pd.DataFrame:
    """
    Lee todos los archivos .csv de la carpeta indicada y los concatena.

    Args:
        carpeta: ruta de la carpeta con los archivos CSV.

    Returns:
        DataFrame unificado con columnas normalizadas.
    """
    ruta = Path(carpeta)
    archivos = list(ruta.glob("*.csv"))

    if not archivos:
        raise FileNotFoundError(f"No se encontraron archivos CSV en '{carpeta}'.")

    frames = []
    for archivo in archivos:
        df = pd.read_csv(archivo, encoding="utf-8")
        df = _normalizar_columnas(df)
        frames.append(df)
        print(f"  Leído: {archivo.name} ({len(df)} registros)")

    resultado = pd.concat(frames, ignore_index=True)
    print(f"  Total combinado: {len(resultado)} registros")
    return resultado
