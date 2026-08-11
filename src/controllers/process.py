from pathlib import Path

import pandas as pd

from logs_setup import logging
from settings import parameters
from utils.dataframe import (
    create_file,
    drop_columns,
    drop_duplicate_columns,
    filter_df,
    normalize_date,
    reorder_columns,
)
from utils.files import read_xlsx_file


def __prepare_df_dispatch(df_dispatch: pd.DataFrame) -> pd.DataFrame:

    message = f"Iniciando limpieza: {df_dispatch.attrs['file_path']}"
    logging(message=message, level="INFO")

    # Filtramos para eliminar filas que no necesitamos
    cleaned_df_dispatch = filter_df(filters=parameters.FILTERS, df=df_dispatch)

    # Removemos columnas duplicadas
    cleaned_df_dispatch = drop_duplicate_columns(target_column="Ciudad", df=cleaned_df_dispatch)

    return cleaned_df_dispatch


def __prepare_file_output(df: pd.DataFrame) -> None:

    message = "Preparando archivo de salida"
    logging(message=message, level="INFO")

    # Extraemos la compañía del técnico y la agregamos a la columna Compañia
    pattern = r"^(?:.+)\s+(TABASCO|TELCOS)\s*$"
    mask = df["Técnico"].str.match(pat=pattern, na=False)
    df.loc[mask, "Compañia"] = df.loc[mask, "Técnico"].str.extract(pat=pattern, expand=False)

    # Renombramos los encabezados de df_output
    df.rename(columns=parameters.FINAL_COLUMNS, inplace=True)

    # Reemplazamos algunos valores
    df["Aliado"] = df["Aliado"].replace("TABASCO OC, LLC. SUCURSAL COLOMBIA", "TABASCO")
    df["Aliado"] = df["Aliado"].replace("CICSA COLOMBIA S.A.", "TABASCO")
    df["Aliado"] = df["Aliado"].replace("TELCOS INGENIERIA S.A.", "TELCOS")

    # Removemos columnas que no necesitamos
    df = drop_columns(df=df, columns_reserve=parameters.COLUMNS_TO_RESERVE)

    # Reordenamos las columnas
    df = reorder_columns(df=df, order=parameters.COLUMN_ORDER)

    # Separamos en DataFrames independientes
    df_visual_telcos = df[df["Aliado"] == "TELCOS"].copy()
    df_visual_tabasco = df[df["Aliado"] == "TABASCO"].copy()

    # Creamos los archivos de salida
    if not df_visual_telcos.empty:
        create_file(df=df_visual_telcos, path=parameters.VISUAL_TELCOS_FILE_PATH)

        message = f"Archivo creado: {parameters.VISUAL_TELCOS_FILE_PATH}"
        logging(message=message, level="INFO")
    if not df_visual_tabasco.empty:
        create_file(df=df_visual_tabasco, path=parameters.VISUAL_TABASCO_FILE_PATH)

        message = f"Archivo creado: {parameters.VISUAL_TABASCO_FILE_PATH}"
        logging(message=message, level="INFO")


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

        if cleaned_df_dispatch.empty:
            continue

        cleaned_dfs_dispatch.append(cleaned_df_dispatch)

    if cleaned_dfs_dispatch == []:
        message = "No se encontraron alertas para los aliados"
        logging(message=message, level="INFO")

        return None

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

    # Preparamos y creamos los archivos de salida
    __prepare_file_output(df=unified_df_dispatch)

    logging(message="Limpieza completada", level="INFO")
