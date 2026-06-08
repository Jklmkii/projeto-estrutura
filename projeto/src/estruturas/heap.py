class HeapMaxima:
    """
    Heap Máxima implementada manualmente.

    Quanto maior a prioridade da interrupção,
    mais próxima ela fica da raiz.
    """

    def __init__(self):
        self.heap = []

    # =====================
    # Índices
    # =====================

    def pai(self, indice):
        return (indice - 1) // 2

    def filho_esquerdo(self, indice):
        return 2 * indice + 1

    def filho_direito(self, indice):
        return 2 * indice + 2

    # =====================
    # Utilidades
    # =====================

    def tamanho(self):
        return len(self.heap)

    def vazia(self):
        return len(self.heap) == 0

    def topo(self):
        if self.vazia():
            return None

        return self.heap[0]

    def trocar(self, i, j):
        self.heap[i], self.heap[j] = (
            self.heap[j],
            self.heap[i]
        )

    # =====================
    # Heapify Up
    # =====================

    def heapify_up(self, indice):

        while indice > 0:

            pai = self.pai(indice)

            if (
                self.heap[indice].prioridade >
                self.heap[pai].prioridade
            ):
                self.trocar(indice, pai)
                indice = pai
            else:
                break

    # =====================
    # Heapify Down
    # =====================

    def heapify_down(self, indice):

        while True:

            maior = indice

            esquerda = self.filho_esquerdo(indice)
            direita = self.filho_direito(indice)

            if (
                esquerda < self.tamanho()
                and
                self.heap[esquerda].prioridade >
                self.heap[maior].prioridade
            ):
                maior = esquerda

            if (
                direita < self.tamanho()
                and
                self.heap[direita].prioridade >
                self.heap[maior].prioridade
            ):
                maior = direita

            if maior != indice:
                self.trocar(indice, maior)
                indice = maior
            else:
                break

    # =====================
    # Inserção
    # =====================

    def inserir(self, interrupcao):

        self.heap.append(interrupcao)

        self.heapify_up(
            self.tamanho() - 1
        )

    # =====================
    # Remoção do maior
    # =====================

    def remover_maximo(self):

        if self.vazia():
            return None

        if self.tamanho() == 1:
            return self.heap.pop()

        raiz = self.heap[0]

        self.heap[0] = self.heap.pop()

        self.heapify_down(0)

        return raiz

    # =====================
    # Visualização
    # =====================

    def listar(self):
        return self.heap