from modelos.processo import Processo

p = Processo(
    processo_id=1,
    prioridade=5,
    deadline=100,
    tempo_execucao=20
)

print(p)