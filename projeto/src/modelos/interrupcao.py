class Interrupcao:

    def __init__(
        self,
        interrupcao_id,
        prioridade
    ):
        self.id = interrupcao_id
        self.prioridade = prioridade

    @classmethod
    def from_dict(cls, dados):
        return cls(
            interrupcao_id=dados["id"],
            prioridade=dados["prioridade"]
        )

    def __str__(self):
        return (
            f"Interrupcao(id={self.id}, "
            f"prioridade={self.prioridade})"
        )