# ============================================================
# CONFIGURAÇÕES GERAIS DO PROJETO
# ============================================================

import os
from dotenv import load_dotenv
from datetime import datetime

# ============================================================
# CARREGAMENTO DO ARQUIVO .ENV
# ============================================================

PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_RAIZ_PROJETO = os.path.dirname(PASTA_BASE)

CAMINHO_ENV = os.path.join(PASTA_RAIZ_PROJETO, ".env")

load_dotenv(CAMINHO_ENV)


# ============================================================
# API JSONPLACEHOLDER
# ============================================================

BASE_URL = os.getenv("BASE_URL")
ENDPOINT_USERS = f"{BASE_URL}{os.getenv('ENDPOINT_USERS')}"
ENDPOINT_POSTS = f"{BASE_URL}{os.getenv('ENDPOINT_POSTS')}"


# ============================================================
# PARÂMETROS DE EXECUÇÃO
# ============================================================

LIMITE_USUARIOS = int(os.getenv("LIMITE_USUARIOS", 10))
TIMEOUT_REQUISICAO = int(os.getenv("TIMEOUT_REQUISICAO", 15))


# ============================================================
# ARQUIVOS E DIRETÓRIOS
# ============================================================

PASTA_RESULTADO = os.path.join(PASTA_BASE, "resultado")
PASTA_LOGS = os.path.join(PASTA_BASE, "logs")

NOME_ARQUIVO_EXCEL = os.getenv(
    "NOME_ARQUIVO_EXCEL",
    "usuarios_posts_consolidado.xlsx"
)

NOME_ARQUIVO_LOG = os.getenv(
    "NOME_ARQUIVO_LOG",
    "execucao_projeto_csn.log"
)


# ============================================================
# STATUS DE PROCESSAMENTO
# ============================================================

STATUS_OK = "OK"
STATUS_SEM_POSTS = "SEM POSTS"
STATUS_ERRO = "ERRO"



# ============================================================
# ORGANIZAÇÃO DE ARQUIVOS FINAIS
# ============================================================
DATA_EXECUCAO = datetime.now()
ANO_MES_EXECUCAO = DATA_EXECUCAO.strftime("%Y_%m")
TIMESTAMP_EXECUCAO = DATA_EXECUCAO.strftime("%Y%m%d_%H%M%S")

PASTA_RESULTADO_MES = os.path.join(
    PASTA_RESULTADO,
    ANO_MES_EXECUCAO
)

PASTA_LOGS_MES = os.path.join(
    PASTA_LOGS,
    ANO_MES_EXECUCAO
)

NOME_ARQUIVO_EXCEL_FINAL = (
    f"usuarios_posts_consolidado_{TIMESTAMP_EXECUCAO}.xlsx"
)

NOME_ARQUIVO_LOG_FINAL = (
    f"execucao_projeto_csn_{TIMESTAMP_EXECUCAO}.log"
)