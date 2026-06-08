class NoDecisao:

    def __init__(
        self,
        regra=None,
        resultado=None
    ):
        self.regra = regra
        self.resultado = resultado

        self.sim = None
        self.nao = None

    def folha(self):
        return self.resultado is not None


class ArvoreDecisao:

    def __init__(self):
        self.raiz = self.criar_arvore()

    def criar_arvore(self):

        bateria_baixa = NoDecisao(
            regra=lambda telemetria, processo:
            telemetria["bateria"] < 20
        )

        processo_critico = NoDecisao(
            regra=lambda telemetria, processo:
            processo.critico
        )

        temperatura_alta = NoDecisao(
            regra=lambda telemetria, processo:
            telemetria["temperatura_cpu"] > 80
        )

        interromper = NoDecisao(
            resultado=True
        )

        manter = NoDecisao(
            resultado=False
        )

        bateria_baixa.sim = processo_critico
        bateria_baixa.nao = temperatura_alta

        processo_critico.sim = manter
        processo_critico.nao = interromper

        temperatura_alta.sim = interromper
        temperatura_alta.nao = manter

        return bateria_baixa

    def avaliar(self, telemetria, processo):

        atual = self.raiz

        while not atual.folha():

            if atual.regra(
                telemetria,
                processo
            ):
                atual = atual.sim
            else:
                atual = atual.nao

        return atual.resultado