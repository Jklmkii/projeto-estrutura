class Processo:
    """
    Representa um processo do escalonador do drone.
    """

    def __init__(
        self,
        processo_id,
        prioridade,
        deadline,
        tempo_execucao,
        critico=False
    ):
        self.id = processo_id
        self.prioridade = prioridade
        self.deadline = deadline
        self.tempo_execucao = tempo_execucao
        self.critico = critico

    @classmethod
    def from_dict(cls, dados):
        return cls(
            processo_id=dados["id"],
            prioridade=dados["prioridade"],
            deadline=dados["deadline"],
            tempo_execucao=dados["tempo_execucao"],
            critico=dados.get("critico", False)
        )

    def to_dict(self):
        return {
            "id": self.id,
            "prioridade": self.prioridade,
            "deadline": self.deadline,
            "tempo_execucao": self.tempo_execucao,
            "critico": self.critico
        }

    def __str__(self):
        return (
            f"Processo("
            f"id={self.id}, "
            f"prioridade={self.prioridade}, "
            f"deadline={self.deadline}, "
            f"tempo_execucao={self.tempo_execucao}, "
            f"critico={self.critico})"
        )

    def __repr__(self):
        return self.__str__()