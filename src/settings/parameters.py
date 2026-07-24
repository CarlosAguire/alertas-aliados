from pathlib import Path

import numpy as np

# Configuración de ruta raíz del proyecto
THIS_FILE = Path(__file__).resolve()
PROJECT_ROOT = THIS_FILE.parent.parent.parent


# Configuraciónes y rutas de archivos
DATA_FOLDER = PROJECT_ROOT / "data"


# Columnas y tipos requeridos para cada archivo
DISPATCH_TYPES = {
    "Técnico": "string",
    "Estado": "string",
    "Intervalos de tiempo": "string",
    "Fecha": "string",
    "Orden de trabajo": "string",
    "Ciudad": "string",
    "Ciudad.1": "string",
    "Ciudad.2": "string",
    "Ciudad.3": "string",
    "Ciudad.4": "string",
    "Ciudad.5": "string",
    "Subtipo de Cliente (subsegmento)": "string",
    "Compañia": "string",
}


# Filtros para el archivo
FILTERS = {
    "exclude": {
        "Estado": "Cancelado",
        "Subtipo de Cliente (subsegmento)": ["PY", "RE", np.nan, None, ""],
    },
}


# Lista de columnas a conservarpara
COLUMNS_TO_RESERVE = [
    "Orden de Trabajo",
    "Subtipo de Cliente",
    "Ciudad",
    "Aliado",
    "Intervalos de Tiempo",
    "Fecha",
]


# Nombre de columnas para el archivo final
FINAL_COLUMNS = {
    "Orden de trabajo": "Orden de Trabajo",
    "Intervalos de tiempo": "Intervalos de Tiempo",
    "Subtipo de Cliente (subsegmento)": "Subtipo de Cliente",
    "Compañia": "Aliado",
}


# Orden de columnas para el archivo final
COLUMN_ORDER = [
    "Orden de Trabajo",
    "Subtipo de Cliente",
    "Ciudad",
    "Aliado",
    "Intervalos de Tiempo",
    "Fecha",
]


# Archivo de salida
VISUAL_TABASCO_FILE_PATH = PROJECT_ROOT / "agenda-tabasco.xlsx"
VISUAL_TELCOS_FILE_PATH = PROJECT_ROOT / "agenda-telcos.xlsx"
