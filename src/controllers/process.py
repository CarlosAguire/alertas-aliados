from pathlib import Path

import pandas as pd

from logs_setup import logging
from settings import parameters
from utils.dataframe import drop_duplicate_columns, filter_df, normalize_date
from utils.files import read_xlsx_file


def __prepare_df_dispatch(df_dispatch: pd.DataFrame) -> pd.DataFrame:

    message = f"Iniciando limpieza: {df_dispatch.attrs['file_path']}"
    logging(message=message, level="INFO")

    # Filtramos para eliminar filas que no necesitamos
    cleaned_df_dispatch = filter_df(filters=parameters.FILTERS, df=df_dispatch)

    # Removemos columnas duplicadas
    cleaned_df_dispatch = drop_duplicate_columns(target_column="Ciudad", df=cleaned_df_dispatch)

    return cleaned_df_dispatch


def run(files: list[Path]) -> None:
    message = "Preparando limpieza de los archivos"
    logging(message=message, level="INFO")

    cleaned_dfs_dispatch: list[pd.DataFrame] = []

    for file_path in files:
        # Leemos el archivo
        df = read_xlsx_file(path=file_path, sheet=0, dtype=parameters.DISPATCH_TYPES)
        df.attrs["file_path"] = file_path

        # Limpiamos el dataframe
        cleaned_df_dispatch = __prepare_df_dispatch(df_dispatch=df.copy())
        cleaned_dfs_dispatch.append(cleaned_df_dispatch)

    # Unimos todos los archivos en uno solo
    unified_df_dispatch = pd.concat(
        objs=cleaned_dfs_dispatch,
        ignore_index=True,
    )
    unified_df_dispatch = normalize_date(
        df=unified_df_dispatch,
        column="Fecha",
        input_format="mm/dd/yy",
    )
