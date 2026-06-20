# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================

import time

from consolidacao_dados import consolidar_dados
from gerador_excel import gerar_excel
from logger_config import configurar_logger


def main():

    tempo_inicio = time.time()

    logger = configurar_logger()

    try:

        logger.info(
            "=" * 80
        )

        logger.info(
            "PROJETO CSN - CONSOLIDAÇÃO DE USUÁRIOS E POSTS"
        )

        logger.info(
            "=" * 80
        )

        logger.info(
            "Iniciando execução do projeto."
        )

        dados, estatisticas = consolidar_dados()

        caminho_arquivo = gerar_excel(
            dados
        )

        tempo_total = round(
            time.time() - tempo_inicio,
            2
        )

        logger.info(
            "Resumo da execução:"
        )

        logger.info(
            f"Usuários retornados pela API: "
            f"{estatisticas['usuarios_retornados_api']}"
        )

        logger.info(
            f"Usuários processados: "
            f"{estatisticas['usuarios_processados']}"
        )

        logger.info(
            f"Posts encontrados: "
            f"{estatisticas['posts_encontrados']}"
        )

        logger.info(
            f"Usuários sem posts: "
            f"{estatisticas['usuarios_sem_posts']}"
        )

        logger.info(
            f"Usuários com erro: "
            f"{estatisticas['usuarios_com_erro']}"
        )

        logger.info(
            f"Total de registros gerados: "
            f"{len(dados)}"
        )

        logger.info(
            f"Arquivo gerado com sucesso: "
            f"{caminho_arquivo}"
        )

        logger.info(
            f"Tempo total de execução: "
            f"{tempo_total} segundos"
        )

        print("\n==================================================")
        print("RESUMO DA EXECUÇÃO")
        print("==================================================")
        print(f"Usuários retornados pela API: {estatisticas['usuarios_retornados_api']}")
        print(f"Usuários processados: {estatisticas['usuarios_processados']}")
        print(f"Posts encontrados: {estatisticas['posts_encontrados']}")
        print(f"Usuários sem posts: {estatisticas['usuarios_sem_posts']}")
        print(f"Usuários com erro: {estatisticas['usuarios_com_erro']}")
        print(f"Total de registros gerados: {len(dados)}")
        print(f"Arquivo gerado: {caminho_arquivo}")
        print(f"Tempo total de execução: {tempo_total} segundos")
        print("==================================================")

    except Exception as erro:

        logger.exception(
            f"Erro não tratado durante a execução: {str(erro)}"
        )

        print("\n==================================================")
        print("ERRO NA EXECUÇÃO")
        print("==================================================")
        print(str(erro))
        print("==================================================")


if __name__ == "__main__":
    main()