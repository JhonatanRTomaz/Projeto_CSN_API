# ============================================================
# CONFIGURAÇÃO DE LOGS
# ============================================================
# Responsável pela configuração centralizada do logging.
# ============================================================

import logging
import os

from config import (
    PASTA_LOGS_MES,
    NOME_ARQUIVO_LOG_FINAL
)


# ============================================================
# CONFIGURAR LOGGER
# ============================================================

def configurar_logger():
    """
    Configura e retorna o logger da aplicação.
    """

    os.makedirs(PASTA_LOGS_MES, exist_ok=True)

    caminho_log = os.path.join(
        PASTA_LOGS_MES,
        NOME_ARQUIVO_LOG_FINAL
    )

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(message)s"
        ),
        handlers=[
            logging.FileHandler(
                caminho_log,
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger("ProjetoCSN")