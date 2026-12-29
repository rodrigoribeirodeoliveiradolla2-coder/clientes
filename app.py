import streamlit as st
import pandas as pd

st.title("Rodrigo Mid-Car")

if "lista" not in st.session_state:
    st.session_state.lista = []

def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

with st.form("novo_cliente", clear_on_submit=True):
    nome = st.text_input("Nome do cliente")
    carro = st.text_input("Carro")
    valor = st.number_input("Valor do serviço (R$)", min_value=0.0, step=50.0, value=None, placeholder="0,00")
    custo = st.number_input("Custo (R$)", min_value=0.0, step=50.0, value=None, placeholder="0,00")
    enviar = st.form_submit_button("Registrar")

if enviar and nome:
    valor = valor or 0.0
    custo = custo or 0.0
    st.session_state.lista.append({
        "Cliente": nome,
        "Carro": carro,
        "Valor": valor,
        "Custo": custo,
        "Lucro": valor - custo,
    })

st.write("Total de clientes:", len(st.session_state.lista))

if st.session_state.lista:
    df = pd.DataFrame(st.session_state.lista)
    bonito = df.copy()
    for col in ["Valor", "Custo", "Lucro"]:
        bonito[col] = bonito[col].apply(reais)
    st.dataframe(bonito)
    st.write("Lucro total:", reais(df["Lucro"].sum()))
