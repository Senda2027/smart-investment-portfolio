def simular(valor_inicial, aporte, taxa_anual, anos):
    if valor_inicial < 0 or aporte < 0 or taxa_anual <= -100 or anos < 1:
        raise ValueError("Parâmetros inválidos")
    taxa_mensal = (1 + taxa_anual / 100) ** (1 / 12) - 1
    saldo = float(valor_inicial)
    serie = [{"mes": 0, "saldo": saldo, "aportes_acumulados": saldo}]
    for mes in range(1, int(anos) * 12 + 1):
        saldo = saldo * (1 + taxa_mensal) + aporte
        serie.append({"mes": mes, "saldo": saldo,
                      "aportes_acumulados": valor_inicial + mes * aporte})
    return serie
