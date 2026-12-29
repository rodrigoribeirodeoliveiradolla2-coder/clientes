import streamlit as st
import pandas as pd

st.markdown("""
<style>
@keyframes balanca {
    0%   { background-position: center, 8% center; }
    50%  { background-position: center, 92% center; }
    100% { background-position: center, 8% center; }
}
.stApp {
    background-image: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
        url("https://raw.githubusercontent.com/rodrigoribeirodeoliveiradolla2-coder/clientes/main/AEE093CD-A81C-4B17-8E0C-99C7A13057C8.png");
    background-size: cover, contain;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-color: #000;
    animation: balanca 12s ease-in-out infinite;
}
</style>
""", unsafe_allow_html=True)

st.title("Rodrigo Mid-Car")

if "lista" not in st.session_state:
    st.session_state.lista = []

def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

CARROS = {
    "Chevrolet": ["Onix", "Prisma", "Celta", "Corsa", "Cruze", "Tracker", "Montana", "S10"],
    "Fiat": ["Uno", "Palio", "Siena", "Strada", "Mobi", "Argo", "Cronos", "Toro"],
    "Volkswagen": ["Gol", "Fox", "Polo", "Voyage", "Saveiro", "Virtus", "T-Cross", "Nivus"],
    "Ford": ["Ka", "Fiesta", "Focus", "EcoSport", "Ranger"],
    "Renault": ["Clio", "Sandero", "Logan", "Kwid", "Duster"],
    "Honda": ["Civic", "Fit", "City", "HR-V"],
    "Toyota": ["Corolla", "Etios", "Yaris", "Hilux"],
    "Hyundai": ["HB20", "Creta", "i30"],
    "Peugeot": ["206", "207", "208", "2008"],
    "Nissan": ["March", "Versa", "Kicks", "Frontier"],
    "Jeep": ["Renegade", "Compass"],
    "Citroën": ["C3", "C4 Cactus"],
}

marca = st.selectbox("Marca", list(CARROS.keys()) + ["Outra"])
if marca == "Outra":
    marca = st.text_input("Digite a marca")
    modelo = st.text_input("Digite o modelo")
else:
    modelo = st.selectbox("Modelo", CARROS[marca] + ["Outro"])
    if modelo == "Outro":
        modelo = st.text_input("Digite o modelo")

with st.form("novo_cliente", clear_on_submit=True):
    nome = st.text_input("Nome do cliente")
    ano = st.number_input("Ano do carro", min_value=1950, max_value=2027, step=1, value=None, placeholder="Ex: 2012")
    valor = st.number_input("Valor do serviço (R$)", min_value=0.0, step=50.0, value=None, placeholder="0,00")
    custo = st.number_input("Custo (R$)", min_value=0.0, step=50.0, value=None, placeholder="0,00")
    enviar = st.form_submit_button("Registrar")

if enviar and nome:
    valor = valor or 0.0
    custo = custo or 0.0
    st.session_state.lista.append({
        "Cliente": nome,
        "Carro": f"{marca} {modelo}",
        "Ano": str(int(ano)) if ano else "-",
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
