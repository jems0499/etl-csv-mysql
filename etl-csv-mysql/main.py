"""
main.py — Orquesta el pipeline ETL completo: extract -> transform -> load.

Uso:
    python main.py
"""

import sys
from src.extract import leer_csvs
from src.transform import transformar
from src.load import cargar


def main():
    print("=== Pipeline ETL CSV -> MySQL ===\n")

    print("[1/3] Extracción...")
    datos = leer_csvs("data")

    print("\n[2/3] Transformación...")
    limpios = transformar(datos)

    print("\n[3/3] Carga...")
    try:
        total = cargar(limpios)
    except Exception as e:
        print(f"\nError durante la carga: {e}")
        print("Verifica tu archivo .env y la conexión a MySQL.")
        sys.exit(1)

    print(f"\nListo. {total} registros procesados correctamente.")


if __name__ == "__main__":
    main()
