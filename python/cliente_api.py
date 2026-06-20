# ============================================================
# CLIENTE DE INTEGRAÇÃO COM A API JSONPLACEHOLDER
# ============================================================
# Responsável pelas chamadas REST da aplicação.
#
# Funcionalidades:
# - Buscar usuários
# - Buscar posts por usuário
# - Tratar timeout
# - Tratar erros HTTP
# - Tratar indisponibilidade da API
# ============================================================

import requests

from config import (
    ENDPOINT_USERS,
    ENDPOINT_POSTS,
    TIMEOUT_REQUISICAO
)


# ============================================================
# BUSCAR USUÁRIOS
# ============================================================

def obter_usuarios():
    """
    Consulta a lista de usuários da API.

    Returns:
        list: usuários retornados pela API

    Raises:
        Exception: erro de comunicação ou resposta inválida
    """

    try:

        response = requests.get(
            ENDPOINT_USERS,
            timeout=TIMEOUT_REQUISICAO
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        raise Exception("Timeout ao consultar usuários.")

    except requests.exceptions.HTTPError as erro:
        raise Exception(
            f"Erro HTTP ao consultar usuários: {erro}"
        )

    except requests.exceptions.RequestException as erro:
        raise Exception(
            f"Falha de comunicação com a API: {erro}"
        )


# ============================================================
# BUSCAR POSTS DE UM USUÁRIO
# ============================================================

def obter_posts_usuario(id_usuario):
    """
    Consulta os posts vinculados a um usuário.

    Args:
        id_usuario (int): identificador do usuário

    Returns:
        list: posts encontrados
    """

    try:

        response = requests.get(
            ENDPOINT_POSTS,
            params={"userId": id_usuario},
            timeout=TIMEOUT_REQUISICAO
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        raise Exception(
            f"Timeout ao consultar posts do usuário {id_usuario}."
        )

    except requests.exceptions.HTTPError as erro:
        raise Exception(
            f"Erro HTTP ao consultar posts do usuário "
            f"{id_usuario}: {erro}"
        )

    except requests.exceptions.RequestException as erro:
        raise Exception(
            f"Falha de comunicação ao consultar posts "
            f"do usuário {id_usuario}: {erro}"
        )