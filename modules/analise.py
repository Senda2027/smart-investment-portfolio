from collections import defaultdict
from modules.carteira import enriquecer

def distribuicao(ativos, chave="categoria"):
    grupos = defaultdict(float)
    for ativo in enriquecer(ativos):
        grupos[ativo[chave]] += ativo["atual"]
    return dict(grupos)

def concentracao(ativos):
    grupos = distribuicao(ativos, "nome")
    total = sum(grupos.values())
    if total <= 0:
        return None, 0.0
    nome = max(grupos, key=grupos.get)
    return nome, grupos[nome] / total * 100
