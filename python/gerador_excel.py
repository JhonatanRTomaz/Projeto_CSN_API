# ============================================================
# GERAÇÃO DO ARQUIVO EXCEL
# ============================================================

import os
import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font

from config import (
    PASTA_RESULTADO_MES,
    NOME_ARQUIVO_EXCEL_FINAL
)


# ============================================================
# GERAR EXCEL
# ============================================================

def gerar_excel(dados_consolidados):
    """
    Gera o arquivo Excel com os dados consolidados.

    Args:
        dados_consolidados (list[dict]): lista de registros consolidados

    Returns:
        str: caminho completo do arquivo gerado
    """

    os.makedirs(
        PASTA_RESULTADO_MES,
        exist_ok=True
    )

    caminho_arquivo = os.path.join(
        PASTA_RESULTADO_MES,
        NOME_ARQUIVO_EXCEL_FINAL
    )

    df = pd.DataFrame(
        dados_consolidados
    )

    df = df.rename(columns={
        "nome": "Nome",
        "email": "Email",
        "username": "Username",
        "city": "City",
        "phone": "Phone",
        "website": "Website",
        "title": "Title",
        "body": "Body",
        "status_execucao": "Status da Execução"
    })

    with pd.ExcelWriter(
        caminho_arquivo,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Consolidado"
        )

    formatar_excel(
        caminho_arquivo
    )

    return caminho_arquivo


# ============================================================
# FORMATAR EXCEL
# ============================================================

def formatar_excel(caminho_arquivo):
    """
    Aplica formatações básicas no Excel gerado.
    """

    workbook = load_workbook(
        caminho_arquivo
    )

    sheet = workbook["Consolidado"]

    sheet.freeze_panes = "A2"

    sheet.auto_filter.ref = sheet.dimensions

    for cell in sheet[1]:

        cell.font = Font(
            bold=True
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    for column_cells in sheet.columns:

        maior_tamanho = 0
        letra_coluna = column_cells[0].column_letter

        for cell in column_cells:

            valor = cell.value

            if valor is not None:

                tamanho = len(
                    str(valor)
                )

                if tamanho > maior_tamanho:
                    maior_tamanho = tamanho

        largura = min(
            maior_tamanho + 2,
            60
        )

        sheet.column_dimensions[letra_coluna].width = largura

    for row in sheet.iter_rows():

        for cell in row:

            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True
            )

    workbook.save(
        caminho_arquivo
    )