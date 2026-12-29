import streamlit as st

st.title("Controle de clientes")

if "clientes" not in st.session_state:
    st.session_state.clientes = 0

novos = st.number_input("Quantos clientes chegaram?", min_value=0, step=1)

if st.button("Somar"):
    st.session_state.clientes += int(novos)

st.write("Total de clientes:", st.session_state.clientes)
