import pandas as pd
import plotly.express as px
import streamlit as st
from database import database as db
from modules.carteira import resumo, enriquecer
from modules.analise import distribuicao, concentracao
from modules.simulacao import simular

st.set_page_config(page_title="Carteira Inteligente", page_icon="💼", layout="wide")
db.init_db()
st.title("💼 Carteira de Investimentos Inteligente")
st.caption("Projeto demonstrativo. Preços informados manualmente; não há integração com cotações ao vivo.")

with st.sidebar:
    st.header("Navegação")
    pagina = st.radio("Escolha uma seção", ["Dashboard", "Gerenciar ativos", "Simulador"])
    if st.button("Inserir dados fictícios"):
        if db.demo():
            st.success("Dados fictícios adicionados")
        else:
            st.info("A carteira já contém ativos")
        st.rerun()

ativos = db.listar()
if pagina == "Dashboard":
    r = resumo(ativos)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Valor investido", f"R$ {r['investido']:,.2f}")
    c2.metric("Valor atual", f"R$ {r['atual']:,.2f}")
    c3.metric("Resultado", f"R$ {r['resultado']:,.2f}")
    c4.metric("Retorno simples", f"{r['rentabilidade_pct']:.2f}%")
    if ativos:
        df = pd.DataFrame(enriquecer(ativos))
        st.dataframe(df.rename(columns={"nome":"Ativo","categoria":"Categoria","quantidade":"Quantidade","preco_medio":"Preço médio","preco_atual":"Preço atual","investido":"Investido","atual":"Valor atual"}).drop(columns=["id"]), hide_index=True, use_container_width=True)
        grupos = distribuicao(ativos)
        if sum(grupos.values()) > 0:
            st.plotly_chart(px.pie(names=list(grupos), values=list(grupos.values()), title="Distribuição por categoria"), use_container_width=True)
        nome, pct = concentracao(ativos)
        if nome:
            st.info(f"Maior concentração por nome de ativo: {nome} ({pct:.1f}% da carteira).")
            if pct >= 40:
                st.warning("Concentração igual ou superior a 40%. Limiar demonstrativo, não recomendação financeira.")
    else:
        st.info("Carteira vazia. Cadastre um ativo ou carregue os dados fictícios na barra lateral.")
elif pagina == "Gerenciar ativos":
    st.subheader("Cadastrar ativo")
    with st.form("cadastro"):
        nome = st.text_input("Nome do ativo")
        categoria = st.selectbox("Categoria", ["Renda fixa", "Ações", "ETF", "FII", "Cripto", "Outros"])
        quantidade = st.number_input("Quantidade", min_value=0.000001, value=1.0, format="%.6f")
        medio = st.number_input("Preço médio (R$)", min_value=0.0, value=100.0)
        atual = st.number_input("Preço atual (R$)", min_value=0.0, value=100.0)
        if st.form_submit_button("Salvar ativo"):
            if not nome.strip(): st.error("Informe o nome do ativo")
            else:
                db.adicionar(nome, categoria, quantidade, medio, atual)
                st.success("Ativo cadastrado")
                st.rerun()
    st.subheader("Editar ou excluir")
    if ativos:
        selecionado = st.selectbox("Ativo", ativos, format_func=lambda a: f"#{a['id']} - {a['nome']}")
        with st.form("edicao"):
            novo_nome = st.text_input("Nome", selecionado["nome"])
            nova_categoria = st.selectbox("Categoria", ["Renda fixa", "Ações", "ETF", "FII", "Cripto", "Outros"], index=["Renda fixa", "Ações", "ETF", "FII", "Cripto", "Outros"].index(selecionado["categoria"]))
            nova_qtd = st.number_input("Quantidade", min_value=0.000001, value=float(selecionado["quantidade"]), format="%.6f")
            novo_medio = st.number_input("Preço médio", min_value=0.0, value=float(selecionado["preco_medio"]))
            novo_atual = st.number_input("Preço atual", min_value=0.0, value=float(selecionado["preco_atual"]))
            if st.form_submit_button("Atualizar"):
                if not novo_nome.strip(): st.error("Informe o nome")
                else:
                    db.atualizar(selecionado["id"], novo_nome, nova_categoria, nova_qtd, novo_medio, novo_atual)
                    st.rerun()
        confirmar = st.checkbox("Confirmo a exclusão do ativo selecionado")
        if st.button("Excluir ativo", disabled=not confirmar):
            db.excluir(selecionado["id"])
            st.rerun()
    else: st.info("Nenhum ativo cadastrado")
else:
    st.subheader("Simulador de aportes")
    st.caption("Cenários matemáticos hipotéticos, sem previsão de mercado, taxas ou impostos.")
    inicial = st.number_input("Valor inicial (R$)", min_value=0.0, value=1000.0)
    aporte = st.number_input("Aporte mensal (R$)", min_value=0.0, value=200.0)
    taxa = st.number_input("Taxa anual hipotética (%)", min_value=-99.0, max_value=1000.0, value=8.0)
    anos = st.slider("Anos", 1, 50, 10)
    serie = pd.DataFrame(simular(inicial, aporte, taxa, anos))
    st.metric("Saldo projetado", f"R$ {serie.iloc[-1]['saldo']:,.2f}")
    st.line_chart(serie.set_index("mes")[["saldo", "aportes_acumulados"]])
