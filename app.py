import streamlit as st
import pandas as pd

st.markdown("""
<style>
@keyframes pingX {
    from { background-position-x: 0%, 0%; }
    to   { background-position-x: 0%, 100%; }
}
@keyframes pingY {
    from { background-position-y: 0%, 0%; }
    to   { background-position-y: 0%, 100%; }
}
.stApp {
    background-image: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
        url("https://raw.githubusercontent.com/rodrigoribeirodeoliveiradolla2-coder/clientes/main/AEE093CD-A81C-4B17-8E0C-99C7A13057C8.png");
    background-size: cover, auto 45%;
    background-repeat: no-repeat;
    background-attachment: fixed;
    background-color: #000;
    animation: pingX 9s linear infinite alternate, pingY 6s linear infinite alternate;
}
</style>
""", unsafe_allow_html=True)

st.title("Rodrigo Mid-Car")

if "lista" not in st.session_state:
    st.session_state.lista = []

def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

CARROS = {
    "Audi": ["A3", "A4", "A5", "Q3", "Q5", "TT"],
    "BMW": ["Série 1", "Série 3", "Série 5", "X1", "X3", "X5"],
    "BYD": ["Dolphin", "Seal", "Song Plus", "Yuan Plus"],
    "Caoa Chery": ["Arrizo 6", "Celer", "QQ", "Tiggo 5x", "Tiggo 7", "Tiggo 8"],
    "Chevrolet": ["Agile", "Astra", "Blazer", "Camaro", "Captiva", "Celta", "Classic", "Cobalt", "Corsa", "Cruze", "Equinox", "Joy", "Kadett", "Malibu", "Meriva", "Montana", "Monza", "Omega", "Onix", "Opala", "Prisma", "S10", "Sonic", "Spin", "Tracker", "Trailblazer", "Vectra", "Zafira"],
    "Citroën": ["Aircross", "Berlingo", "C3", "C4 Cactus", "C4 Lounge", "C4 Pallas", "Jumpy", "Xsara Picasso"],
    "Dodge": ["Journey", "Ram"],
    "Fiat": ["147", "500", "Argo", "Bravo", "Cronos", "Doblò", "Fastback", "Fiorino", "Grand Siena", "Idea", "Linea", "Mobi", "Palio", "Pulse", "Punto", "Siena", "Stilo", "Strada", "Toro", "Uno"],
    "Ford": ["Belina", "Corcel", "Courier", "Del Rey", "EcoSport", "Edge", "Escort", "Fiesta", "Focus", "Fusion", "Ka", "Maverick", "Ranger", "Territory"],
    "GWM": ["Haval H6", "Ora 03"],
    "Honda": ["Accord", "City", "Civic", "CR-V", "Fit", "HR-V", "WR-V"],
    "Hyundai": ["Azera", "Creta", "Elantra", "HB20", "HB20S", "HR", "i30", "ix35", "Santa Fe", "Tucson", "Veloster"],
    "JAC": ["J3", "J5", "J6", "T40"],
    "Jeep": ["Cherokee", "Commander", "Compass", "Renegade", "Wrangler"],
    "Kia": ["Bongo", "Cerato", "Picanto", "Sorento", "Soul", "Sportage", "Stonic"],
    "Land Rover": ["Defender", "Discovery", "Evoque", "Freelander"],
    "Mercedes-Benz": ["Classe A", "Classe C", "Classe E", "GLA", "GLC", "Sprinter"],
    "Mitsubishi": ["ASX", "Eclipse Cross", "L200 Triton", "Lancer", "Outlander", "Pajero", "Pajero Sport", "Pajero TR4"],
    "Nissan": ["Frontier", "Kicks", "Livina", "March", "Sentra", "Tiida", "Versa"],
    "Peugeot": ["205", "206", "207", "208", "307", "308", "408", "2008", "3008", "Expert", "Partner"],
    "Porsche": ["911", "Cayenne", "Macan"],
    "Renault": ["Captur", "Clio", "Duster", "Fluence", "Kangoo", "Kwid", "Logan", "Master", "Megane", "Oroch", "Sandero", "Scenic", "Stepway"],
    "Subaru": ["Forester", "Impreza", "XV"],
    "Suzuki": ["Grand Vitara", "Jimny", "S-Cross", "Swift", "Vitara"],
    "Toyota": ["Camry", "Corolla", "Corolla Cross", "Etios", "Hilux", "RAV4", "SW4", "Yaris"],
    "Troller": ["T4"],
    "Volkswagen": ["Amarok", "Fox", "Fusca", "Gol", "Golf", "Jetta", "Kombi", "Nivus", "Parati", "Passat", "Polo", "Santana", "Saveiro", "T-Cross", "Taos", "Tiguan", "up!", "Virtus", "Voyage"],
    "Volvo": ["S60", "XC40", "XC60", "XC90"],
}

marca = st.selectbox("Marca", sorted(CARROS.keys()) + ["Outra"])
if marca == "Outra":
    marca = st.text_input("Digite a marca")
    modelo = st.text_input("Digite o modelo")
else:
    modelo = st.selectbox("Modelo", sorted(CARROS[marca]) + ["Outro"])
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
