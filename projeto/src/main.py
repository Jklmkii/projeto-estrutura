import json
import os

from modelos.processo import Processo
from modelos.interrupcao import Interrupcao

from estruturas.avl import AVL
from estruturas.heap import HeapMaxima
from estruturas.arvore_decisao import ArvoreDecisao


# ==========================
# Caminhos dos arquivos
# ==========================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

ARQUIVO_ENTRADA = os.path.join(
    BASE_DIR,
    "..",
    "data",
    "input_estresse.json"
)

ARQUIVO_SAIDA = os.path.join(
    BASE_DIR,
    "..",
    "data",
    "output.json"
)


# ==========================
# Leitura JSON
# ==========================

def carregar_entrada(caminho):

    with open(
        caminho,
        "r",
        encoding="utf-8"
    ) as arquivo:

        return json.load(arquivo)


# ==========================
# Escrita JSON
# ==========================

def salvar_saida(
    caminho,
    dados
):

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


# ==========================
# Processamento principal
# ==========================

def processar():

    print(
        "Carregando dados..."
    )

    entrada = carregar_entrada(
        ARQUIVO_ENTRADA
    )

    telemetria = entrada[
        "telemetria"
    ]

    avl = AVL()

    heap = HeapMaxima()

    arvore = (
        ArvoreDecisao()
    )

    processos_executados = []

    processos_interrompidos = []

    interrupcoes_processadas = []

    total_processos = 0

    total_interrupcoes = 0

    # ======================
    # Carrega processos
    # ======================

    print(
        "Inserindo processos na AVL..."
    )

    for dados in entrada[
        "processos"
    ]:

        processo = (
            Processo.from_dict(
                dados
            )
        )

        avl.inserir(
            processo
        )

        total_processos += 1

    # ======================
    # Carrega interrupções
    # ======================

    print(
        "Inserindo interrupções na Heap..."
    )

    for dados in entrada[
        "interrupcoes"
    ]:

        interrupcao = (
            Interrupcao.from_dict(
                dados
            )
        )

        heap.inserir(
            interrupcao
        )

        total_interrupcoes += 1

    # ======================
    # Processa interrupções
    # ======================

    print(
        "Processando interrupções..."
    )

    while not heap.vazia():

        interrupcao = (
            heap.remover_maximo()
        )

        interrupcoes_processadas.append(
            interrupcao.id
        )

    # ======================
    # Processa processos
    # ======================

    print(
        "Processando processos..."
    )

    processos_ordenados = (
        avl.em_ordem()
    )

    for processo in (
        processos_ordenados
    ):

        interromper = (
            arvore.avaliar(
                telemetria,
                processo
            )
        )

        if interromper:

            processos_interrompidos.append(
                processo.id
            )

        else:

            processos_executados.append(
                processo.id
            )

    # ======================
    # Gera saída
    # ======================

    saida = {

        "estatisticas": {

            "total_processos":
                total_processos,

            "total_interrupcoes":
                total_interrupcoes,

            "processos_executados":
                len(
                    processos_executados
                ),

            "processos_interrompidos":
                len(
                    processos_interrompidos
                )
        },

        "interrupcoes_processadas":
            interrupcoes_processadas,

        "processos_executados":
            processos_executados,

        "processos_interrompidos":
            processos_interrompidos
    }

    salvar_saida(
        ARQUIVO_SAIDA,
        saida
    )

    print(
        "\n=== PROCESSAMENTO CONCLUÍDO ==="
    )

    print(
        f"Processos: {total_processos}"
    )

    print(
        f"Interrupções: {total_interrupcoes}"
    )

    print(
        f"Executados: "
        f"{len(processos_executados)}"
    )

    print(
        f"Interrompidos: "
        f"{len(processos_interrompidos)}"
    )

    print(
        f"Saída: {ARQUIVO_SAIDA}"
    )


if __name__ == "__main__":
    processar()