import json
import random
import os


TOTAL_PROCESSOS = 50000
TOTAL_INTERRUPCOES = 1000


def gerar_telemetria():

    return {
        "bateria": random.randint(5, 100),
        "temperatura_cpu": random.randint(20, 100),
        "velocidade": random.randint(0, 120)
    }


def gerar_processo(pid):

    return {
        "id": pid,

        "prioridade":
            random.randint(1, 100),

        "deadline":
            random.randint(1, 100000),

        "tempo_execucao":
            random.randint(1, 500),

        "critico":
            random.choice(
                [True, False]
            )
    }


def gerar_interrupcao(iid):

    return {
        "id": iid,

        "prioridade":
            random.randint(
                1000,
                10000
            )
    }


def gerar_dados():

    print(
        "Gerando processos..."
    )

    processos = []

    for i in range(
        TOTAL_PROCESSOS
    ):

        processos.append(
            gerar_processo(i + 1)
        )

        if (
            (i + 1) % 10000 == 0
        ):
            print(
                f"{i+1} processos gerados"
            )

    print(
        "Gerando interrupções..."
    )

    interrupcoes = []

    for i in range(
        TOTAL_INTERRUPCOES
    ):

        interrupcoes.append(
            gerar_interrupcao(i + 1)
        )

    return {

        "telemetria":
            gerar_telemetria(),

        "processos":
            processos,

        "interrupcoes":
            interrupcoes
    }


def salvar_arquivo(dados):

    base_dir = os.path.dirname(
        os.path.abspath(__file__)
    )

    caminho = os.path.join(
        base_dir,
        "data",
        "input_estresse.json"
    )

    with open(
        caminho,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nArquivo salvo em:")
    print(caminho)


def main():

    print(
        "Iniciando geração..."
    )

    dados = gerar_dados()

    salvar_arquivo(dados)

    print(
        "\nConcluído."
    )


if __name__ == "__main__":
    main()