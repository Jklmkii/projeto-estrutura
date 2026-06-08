class NoAVL:

    def __init__(self, processo):
        self.processo = processo
        self.esquerda = None
        self.direita = None
        self.altura = 1


class AVL:

    def __init__(self):
        self.raiz = None

    # =====================
    # Chave de comparação
    # =====================

    def chave(self, processo):
        return (
            processo.deadline,
            processo.id
        )

    # =====================
    # Auxiliares
    # =====================

    def altura(self, no):

        if no is None:
            return 0

        return no.altura

    def atualizar_altura(self, no):

        no.altura = 1 + max(
            self.altura(no.esquerda),
            self.altura(no.direita)
        )

    def fator_balanceamento(self, no):

        if no is None:
            return 0

        return (
            self.altura(no.esquerda)
            - self.altura(no.direita)
        )

    # =====================
    # Rotações
    # =====================

    def rotacao_direita(self, y):

        if y is None:
            return y

        x = y.esquerda

        if x is None:
            return y

        t2 = x.direita

        x.direita = y
        y.esquerda = t2

        self.atualizar_altura(y)
        self.atualizar_altura(x)

        return x

    def rotacao_esquerda(self, x):

        if x is None:
            return x

        y = x.direita

        if y is None:
            return x

        t2 = y.esquerda

        y.esquerda = x
        x.direita = t2

        self.atualizar_altura(x)
        self.atualizar_altura(y)

        return y

    # =====================
    # Inserção
    # =====================

    def inserir(self, processo):

        self.raiz = self._inserir(
            self.raiz,
            processo
        )

    def _inserir(
        self,
        no,
        processo
    ):

        if no is None:
            return NoAVL(processo)

        chave_nova = self.chave(processo)
        chave_atual = self.chave(no.processo)

        if chave_nova < chave_atual:

            no.esquerda = self._inserir(
                no.esquerda,
                processo
            )

        else:

            no.direita = self._inserir(
                no.direita,
                processo
            )

        self.atualizar_altura(no)

        balanceamento = (
            self.fator_balanceamento(no)
        )

        # LL
        if (
            balanceamento > 1
            and chave_nova <
            self.chave(
                no.esquerda.processo
            )
        ):
            return self.rotacao_direita(no)

        # RR
        if (
            balanceamento < -1
            and chave_nova >
            self.chave(
                no.direita.processo
            )
        ):
            return self.rotacao_esquerda(no)

        # LR
        if (
            balanceamento > 1
            and chave_nova >
            self.chave(
                no.esquerda.processo
            )
        ):

            no.esquerda = (
                self.rotacao_esquerda(
                    no.esquerda
                )
            )

            return self.rotacao_direita(no)

        # RL
        if (
            balanceamento < -1
            and chave_nova <
            self.chave(
                no.direita.processo
            )
        ):

            no.direita = (
                self.rotacao_direita(
                    no.direita
                )
            )

            return self.rotacao_esquerda(no)

        return no

    # =====================
    # Busca
    # =====================

    def buscar(self, deadline):

        return self._buscar(
            self.raiz,
            deadline
        )

    def _buscar(
        self,
        no,
        deadline
    ):

        if no is None:
            return None

        if (
            deadline ==
            no.processo.deadline
        ):
            return no.processo

        if (
            deadline <
            no.processo.deadline
        ):
            return self._buscar(
                no.esquerda,
                deadline
            )

        return self._buscar(
            no.direita,
            deadline
        )

    # =====================
    # Em Ordem
    # =====================

    def em_ordem(self):

        elementos = []

        self._em_ordem(
            self.raiz,
            elementos
        )

        return elementos

    def _em_ordem(
        self,
        no,
        elementos
    ):

        if no is None:
            return

        self._em_ordem(
            no.esquerda,
            elementos
        )

        elementos.append(
            no.processo
        )

        self._em_ordem(
            no.direita,
            elementos
        )


    # =====================
    # Estatísticas
    # =====================

    def quantidade_nos(self):

        return self._contar(
            self.raiz
        )

    def _contar(self, no):

        if no is None:
            return 0

        return (
            1
            + self._contar(
                no.esquerda
            )
            + self._contar(
                no.direita
            )
        )