# ============================================================
# CONSOLIDAÇÃO DE DADOS
# ============================================================

import logging

from cliente_api import (
    obter_usuarios,
    obter_posts_usuario
)

from config import (
    LIMITE_USUARIOS,
    STATUS_OK,
    STATUS_SEM_POSTS,
    STATUS_ERRO
)

logger = logging.getLogger(
    "ProjetoCSN"
)


# ============================================================
# CONSOLIDAR DADOS
# ============================================================

def consolidar_dados():
    """
    Executa a consolidação completa dos dados.

    Returns:
        tuple: dados consolidados e estatísticas da execução
    """

    dados_consolidados = []

    estatisticas = {
        "usuarios_retornados_api": 0,
        "usuarios_processados": 0,
        "posts_encontrados": 0,
        "usuarios_sem_posts": 0,
        "usuarios_com_erro": 0
    }

    usuarios = obter_usuarios()

    estatisticas["usuarios_retornados_api"] = len(
        usuarios
    )

    logger.info(
        f"Usuários retornados pela API: "
        f"{len(usuarios)}"
    )

    usuarios = usuarios[:LIMITE_USUARIOS]

    estatisticas["usuarios_processados"] = len(
        usuarios
    )

    logger.info(
        f"Usuários considerados para "
        f"processamento: {len(usuarios)}"
    )

    for usuario in usuarios:

        logger.info(
            f"Processando usuário "
            f"{usuario['id']} - "
            f"{usuario['name']}"
        )

        try:

            posts = obter_posts_usuario(
                usuario["id"]
            )

            logger.info(
                f"Usuário {usuario['id']} "
                f"possui {len(posts)} posts."
            )

            if not posts:

                estatisticas["usuarios_sem_posts"] += 1

                logger.warning(
                    f"Usuário {usuario['id']} "
                    f"não possui posts."
                )

                dados_consolidados.append({
                    "nome": usuario["name"],
                    "email": usuario["email"],
                    "username": usuario["username"],
                    "city": usuario["address"]["city"],
                    "phone": usuario["phone"],
                    "website": usuario["website"],
                    "title": "",
                    "body": "",
                    "status_execucao": STATUS_SEM_POSTS
                })

                continue

            estatisticas["posts_encontrados"] += len(
                posts
            )

            for post in posts:

                dados_consolidados.append({
                    "nome": usuario["name"],
                    "email": usuario["email"],
                    "username": usuario["username"],
                    "city": usuario["address"]["city"],
                    "phone": usuario["phone"],
                    "website": usuario["website"],
                    "title": post["title"],
                    "body": post["body"],
                    "status_execucao": STATUS_OK
                })

        except Exception as erro:

            estatisticas["usuarios_com_erro"] += 1

            logger.error(
                f"Erro ao processar usuário "
                f"{usuario['id']}: "
                f"{str(erro)}"
            )

            dados_consolidados.append({
                "nome": usuario.get("name", ""),
                "email": usuario.get("email", ""),
                "username": usuario.get("username", ""),
                "city": usuario.get("address", {}).get("city", ""),
                "phone": usuario.get("phone", ""),
                "website": usuario.get("website", ""),
                "title": "",
                "body": "",
                "status_execucao": STATUS_ERRO
            })

    return dados_consolidados, estatisticas