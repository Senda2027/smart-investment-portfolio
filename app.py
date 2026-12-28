import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import database as db
from modules.finance import positions,summary,allocation,concentration,simulate
st.set_page_config(page_title='Carteira Inteligente 2.0',page_icon='💹',layout='wide')
st.markdown('''<style>.block-container{max-width:1200px;padding-top:2rem}[data-testid="stMetric"]{background:#17273c;padding:18px;border:1px solid #34506b;border-radius:15px}.hero{background:linear-gradient(120deg,#12443e,#192b50);padding:25px;border-radius:18px;margin-bottom:25px}.hero h1{margin:0}</style>''',unsafe_allow_html=True)
db.init()
def brl(x):return 'R$ '+f'{x:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
categories=['Renda fixa','Ações','ETF','FII','Cripto','Outros']
with st.sidebar:
    st.title('💹 Smart Portfolio')
    st.caption('VERSÃO 2.0')
    page=st.radio('Navegação',['📊 Dashboard','💼 Ativos','📈 Simulador','ℹ️ Sobre'])
    if st.button('✨ Inserir dados fictícios'):
        db.demo();st.rerun()
    st.warning('Demonstração pública: não insira dados privados ou reais.')
rows=db.all_assets();invested,value,profit,pct=summary(rows)
st.markdown('<div class="hero"><h1>Carteira de Investimentos Inteligente</h1><p>Patrimônio, diversificação e cenários em um só lugar.</p></div>',unsafe_allow_html=True)
if page=='📊 Dashboard':
    a,b,c,d=st.columns(4)
    a.metric('Patrimônio atual',brl(value));b.metric('Capital investido',brl(invested));c.metric('Resultado',brl(profit));d.metric('Retorno simples',f'{pct:.2f}%')
    if rows:
        left,right=st.columns(2)
        with left:
            st.subheader('Distribuição por classe')
            alloc=allocation(rows)
            if sum(alloc.values())>0:
                fig=px.pie(names=list(alloc),values=list(alloc.values()),hole=.62,color_discrete_sequence=['#24D8A3','#6197FF','#F2B45E','#BB8EFF'])
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',margin=dict(l=0,r=0,t=0,b=0))
                st.plotly_chart(fig,use_container_width=True)
            else:st.info('Sem valores positivos.')
        with right:
            st.subheader('Insights automáticos')
            name,share=concentration(rows)
            if name:st.info(f'Maior posição: {name} ({share:.1f}% da carteira).')
            st.info(f'{len(rows)} posições cadastradas.')
            if share>=40:st.warning('Concentração acima do limiar ilustrativo de 40%.')
            st.caption('Análise por regras, não por IA preditiva.')
        df=pd.DataFrame(positions(rows))
        st.subheader('Posições')
        st.dataframe(df[['name','category','qty','cost','price','invested','value']],hide_index=True,use_container_width=True)
        st.download_button('⬇️ Exportar CSV',df.to_csv(index=False).encode('utf-8-sig'),'carteira.csv','text/csv')
    else:st.info('Carteira vazia. Insira dados fictícios ou cadastre um ativo.')
elif page=='💼 Ativos':
    st.subheader('Cadastrar ativo')
    with st.form('add'):
        name=st.text_input('Nome');cat=st.selectbox('Categoria',categories)
        a,b,c=st.columns(3)
        qty=a.number_input('Quantidade',min_value=0.000001,value=1.0,format='%.6f')
        cost=b.number_input('Custo unitário',min_value=0.0,value=100.0)
        price=c.number_input('Preço atual',min_value=0.0,value=100.0)
        if st.form_submit_button('Adicionar'):
            if name.strip():db.save(name,cat,qty,cost,price);st.rerun()
            else:st.error('Informe o nome.')
    if rows:
        st.subheader('Editar ou remover')
        selected=st.selectbox('Posição',rows,format_func=lambda x:f"{x['id']} · {x['name']}")
        with st.form(f"edit_{selected['id']}"):
            en=st.text_input('Nome do ativo',selected['name'])
            ec=st.selectbox('Categoria do ativo',categories,index=categories.index(selected['category']))
            x,y,z=st.columns(3)
            eq=x.number_input('Nova quantidade',min_value=0.000001,value=float(selected['qty']),format='%.6f')
            e_cost=y.number_input('Novo custo',min_value=0.0,value=float(selected['cost']))
            ep=z.number_input('Novo preço',min_value=0.0,value=float(selected['price']))
            if st.form_submit_button('Salvar alterações'):
                if en.strip():db.save(en,ec,eq,e_cost,ep,selected['id']);st.rerun()
                else:st.error('Informe o nome.')
        if st.checkbox('Confirmo a exclusão') and st.button('Excluir posição'):
            db.delete(selected['id']);st.rerun()
elif page=='📈 Simulador':
    st.subheader('Simulação de cenários hipotéticos')
    a,b,c,d=st.columns(4)
    initial=a.number_input('Valor inicial',min_value=0.0,value=1000.0)
    monthly=b.number_input('Aporte mensal',min_value=0.0,value=200.0)
    annual=c.number_input('Taxa anual (%)',min_value=-99.0,max_value=1000.0,value=8.0)
    years=d.slider('Anos',1,50,10)
    fig=go.Figure()
    for rate,label,color in [(max(-99,annual-3),'Conservador','#6E9FFF'),(annual,'Principal','#25D7A2'),(annual+3,'Otimista','#F3B75D')]:
        data=simulate(initial,monthly,rate,years)
        fig.add_trace(go.Scatter(x=[x[0]/12 for x in data],y=[x[1] for x in data],name=f'{label} ({rate:.1f}% a.a.)',line=dict(color=color,width=3)))
        if label=='Principal':st.metric('Saldo no cenário principal',brl(data[-1][1]))
    fig.update_layout(xaxis_title='Anos',yaxis_title='Saldo (R$)',paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig,use_container_width=True)
    st.caption('Sem impostos, inflação ou custos. Taxas constantes são hipóteses, não previsões.')
else:
    st.write('Projeto educacional em Python, Streamlit, SQLite e Plotly. Sem cotações ao vivo ou autenticação.')
    st.link_button('GitHub','https://github.com/Senda2027/smart-investment-portfolio')
