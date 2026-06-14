# ETL CSV → MySQL

Pipeline de **ETL (Extract, Transform, Load)** en Python que lee archivos CSV, los limpia y deduplica, y los carga en una base de datos MySQL. Pensado para procesar cargas masivas de registros de forma automatizada y confiable.

Este proyecto es una versión de portafolio que reproduce un flujo de trabajo real de integración de datos, usando **datos sintéticos** de ejemplo.

## ¿Qué hace?

1. **Extract** — Lee uno o varios archivos CSV desde la carpeta `data/`, detectando automáticamente variantes en los nombres de columnas.
2. **Transform** — Limpia los datos: normaliza texto, valida formatos, elimina espacios y descarta duplicados mediante una clave compuesta.
3. **Load** — Inserta los registros limpios en una tabla MySQL, usando transacciones para garantizar la integridad de los datos.

## Características

- Procesamiento de archivos CSV de gran volumen (probado con +10,000 registros por carga).
- Detección automática de variantes en nombres de columnas (p. ej. `correo`, `email`, `e-mail`).
- Deduplicación global mediante clave compuesta configurable.
- Carga transaccional: si algo falla, no se inserta nada a medias.
- Credenciales fuera del código, gestionadas con variables de entorno (`.env`).
- Salida con codificación UTF-8.

## Tecnologías

Python · pandas · MySQL · SQLAlchemy · python-dotenv

## Estructura del proyecto

```
etl-csv-mysql/
├── data/
│   └── ejemplo_clientes.csv   # datos sintéticos de ejemplo
├── src/
│   ├── extract.py             # lectura de CSV
│   ├── transform.py           # limpieza y deduplicación
│   └── load.py                # carga a MySQL
├── main.py                    # orquesta el pipeline completo
├── requirements.txt
├── .env.example               # plantilla de configuración
└── .gitignore
```

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/jems0499/etl-csv-mysql.git
cd etl-csv-mysql

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar credenciales
cp .env.example .env
# Edita .env con los datos de tu base MySQL
```

## Uso

```bash
python main.py
```

El pipeline leerá los CSV de `data/`, los procesará y cargará los registros en la tabla configurada.

## Configuración (.env)

```
DB_HOST=localhost
DB_PORT=3306
DB_NAME=mi_base
DB_USER=mi_usuario
DB_PASSWORD=mi_password
TABLE_NAME=clientes
```

## Notas

Los datos incluidos en `data/ejemplo_clientes.csv` son **ficticios**, generados únicamente para demostrar el funcionamiento del pipeline.

## Autor

**Juan Eduardo Morales Segoviano**
Estudiante de Ciencias de la Informática — IPN
[LinkedIn](https://www.linkedin.com/in/jems0499) · [GitHub](https://github.com/jems0499)
