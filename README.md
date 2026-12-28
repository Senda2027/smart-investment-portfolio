# 💹 Smart Investment Portfolio 2.0

Dashboard educacional para acompanhar ativos com preços inseridos manualmente, desenvolvido por [Senda2027](https://github.com/Senda2027).

## Recursos
- Tema escuro, métricas financeiras e gráfico de alocação.
- Cadastro, edição e remoção de posições com SQLite.
- Insights de concentração baseados em regras transparentes.
- Simulador com três cenários hipotéticos.
- Exportação CSV, dados fictícios e testes automatizados.

## Executar

```bash
python -m venv .venv
# Ative o ambiente virtual
pip install -r requirements.txt
streamlit run app.py
```

## Publicar
Substitua os arquivos antigos no repositório `Senda2027/smart-investment-portfolio` pelos arquivos deste pacote, preservando a estrutura das pastas. O arquivo principal do Streamlit Community Cloud é `app.py`, na branch `main`.

## Testes

```bash
python -m pytest -q
```

## Limitações e privacidade
**Use apenas dados fictícios na versão pública.** A aplicação não possui autenticação e utiliza SQLite no servidor, portanto dados podem ser compartilhados entre visitantes ou perdidos quando a hospedagem reiniciar. Não é adequada para informações financeiras pessoais. Não há cotações em tempo real, histórico de transações, impostos ou IA preditiva. Retorno simples não equivale a rentabilidade ponderada no tempo. Cenários não são recomendações financeiras.

## Próximos passos
- Autenticação e persistência por usuário
- Histórico de transações e dividendos
- Indicadores estatísticos com séries históricas
- Testes de interface

## Licença
MIT.
