# 💼 Smart Investment Portfolio

**Carteira de Investimentos Inteligente** | Python • Streamlit • SQLite • Plotly

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python) ![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit) ![License](https://img.shields.io/badge/License-MIT-green)

Aplicação web educacional para registrar ativos, acompanhar valores informados manualmente, visualizar concentração da carteira e simular aportes futuros.

## ✨ Funcionalidades implementadas

- Dashboard com patrimônio investido, valor atual, resultado e retorno simples.
- Gráfico interativo de distribuição por categoria.
- Cadastro, edição e exclusão de ativos com persistência SQLite.
- Indicador de concentração por nome do ativo.
- Simulador de juros compostos com aportes mensais.
- Dados fictícios opcionais para demonstração.
- Testes automatizados e workflow GitHub Actions.

> **Limitações:** não há integração com cotações em tempo real, histórico de transações, impostos, dividendos ou previsão com IA. O retorno exibido é a variação simples entre custo e valor atual, não uma medida de rentabilidade ponderada no tempo.

## 🛠️ Tecnologias

Python 3.11+, Streamlit, Pandas, Plotly, SQLite (biblioteca padrão) e Pytest.

## 🚀 Instalação

```bash
git clone https://github.com/Senda2027/smart-investment-portfolio.git
cd smart-investment-portfolio
python -m venv .venv
```

Ative o ambiente virtual:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

```bash
pip install -r requirements.txt
streamlit run app.py
```

O aplicativo será aberto no navegador. Use **Inserir dados fictícios** para explorar o dashboard. O banco SQLite será criado automaticamente em `database/investimentos.db` e não será versionado.

## 🧪 Testes

```bash
python -m pytest -q
```

## 📁 Estrutura

```text
smart-investment-portfolio/
├── app.py
├── database/
│   └── database.py
├── modules/
│   ├── carteira.py
│   ├── analise.py
│   └── simulacao.py
├── tests/
│   ├── test_carteira.py
│   └── test_simulacao.py
├── .github/workflows/tests.yml
├── requirements.txt
├── LICENSE
└── README.md
```

## 📈 Como funciona a simulação

A taxa anual hipotética é convertida em taxa mensal equivalente: `i = (1 + taxa_anual/100)^(1/12) - 1`. A cada mês, o saldo é capitalizado e o aporte mensal é adicionado ao final do período. Não são descontados impostos, inflação ou custos.

## 🗺️ Roadmap

- [x] MVP com cadastro e dashboard
- [x] SQLite e testes
- [x] Simulador de cenários
- [ ] Histórico de movimentações e dividendos
- [ ] Importação/exportação CSV
- [ ] Autenticação e múltiplos usuários
- [ ] Integração opcional com fontes de preços
- [ ] Análises estatísticas avançadas

## 🔐 Privacidade

O banco é local e não deve ser enviado ao GitHub. Não armazene credenciais no código. A aplicação é uma demonstração local, sem autenticação: não a exponha publicamente com dados pessoais sem implementar controles adicionais.

## ⚠️ Aviso

Projeto educacional, sem recomendação financeira. Cenários hipotéticos não garantem resultados futuros.

## 🤝 Contribuição

Abra uma issue para relatar problemas ou envie um pull request com testes para suas alterações.

## 📄 Licença

MIT. Consulte [LICENSE](LICENSE).

## 👨‍💻 Autor

[Senda2027](https://github.com/Senda2027)
