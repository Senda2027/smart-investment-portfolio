def enriquecer(ativos):
    return [{**a, "investido": a["quantidade"] * a["preco_medio"],
             "atual": a["quantidade"] * a["preco_atual"]} for a in ativos]

def resumo(ativos):
    itens = enriquecer(ativos)
    investido = sum(a["investido"] for a in itens)
    atual = sum(a["atual"] for a in itens)
    return {"investido": investido, "atual": atual,
            "resultado": atual - investido,
            "rentabilidade_pct": (atual / investido - 1) * 100 if investido > 0 else 0.0}
