"""
Load: carga del DataFrame limpio a una tabla MySQL.

Las credenciales se leen de variables de entorno (.env), nunca van en el código.
La inserción es transaccional: si falla, no se carga nada a medias.
"""

import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()


def _crear_engine():
    """Construye el engine de SQLAlchemy a partir del .env."""
    usuario = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    puerto = os.getenv("DB_PORT", "3306")
    base = os.getenv("DB_NAME")

    if not all([usuario, password, base]):
        raise EnvironmentError(
            "Faltan variables de entorno. Copia .env.example a .env y complétalo."
        )

    url = f"mysql+pymysql://{usuario}:{password}@{host}:{puerto}/{base}?charset=utf8mb4"
    return create_engine(url)


def cargar(df: pd.DataFrame, tabla: str = None) -> int:
    """
    Carga el DataFrame en la tabla MySQL indicada.

    Args:
        df: DataFrame limpio.
        tabla: nombre de la tabla destino (por defecto, TABLE_NAME del .env).

    Returns:
        Número de registros cargados.
    """
    tabla = tabla or os.getenv("TABLE_NAME", "clientes")
    engine = _crear_engine()

    # La transacción asegura que la carga sea atómica.
    with engine.begin() as conexion:
        df.to_sql(tabla, con=conexion, if_exists="append", index=False)

    print(f"  Cargados {len(df)} registros en la tabla '{tabla}'.")
    return len(df)
