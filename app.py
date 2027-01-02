import streamlit as st
from urllib.parse import quote

st.set_page_config(page_title="Frango Louco", page_icon="🍗")

st.markdown("""
<style>
button { min-height: 55px; font-size: 18px !important; }
</style>
""", unsafe_allow_html=True)

st.title("🍗 Frango Louco")
st.write("Faça seu pedido rapidinho pelo WhatsApp")

nome = st.text_input("Seu nome")
telefone = st.text_input("Seu telefone")
telefone2 = st.text_input("Segundo número (opcional)")

st.subheader("Escolha o frango")
frangos = {
    "🍗 Com batata - R$ 35": 35,
    "🍗 Sem batata - R$ 30": 30,
}
frango = st.pills("Frango", list(frangos.keys()), default=list(frangos.keys())[0], label_visibility="collapsed")
if not frango:
    frango = list(frangos.keys())[0]

if "qtd" not in st.session_state:
    st.session_state.qtd = 1

st.write("**Quantidade de frango**")
c1, c2, c3 = st.columns(3)
if c1.button("➖", use_container_width=True):
    st.session_state.qtd = max(1, st.session_state.qtd - 1)
c2.markdown(f"<h2 style='text-align:center'>{st.session_state.qtd}</h2>", unsafe_allow_html=True)
if c3.button("➕", use_container_width=True):
    st.session_state.qtd += 1

st.subheader("Refrigerante")
refris = {
    "Sem refrigerante": 0,
    "Coca-Cola 2L - R$ 15": 15,
    "Guaraná 2L - R$ 12": 12,
    "Coca-Cola lata - R$ 6": 6,
}
refri = st.pills("Refrigerante", list(refris.keys()), default="Sem refrigerante", label_visibility="collapsed")
if not refri:
    refri = "Sem refrigerante"

qtd_refri = 0
if refris[refri] > 0:
    qtd_refri = st.number_input("Quantidade de refrigerante", min_value=1, value=1, step=1)

st.subheader("Entrega ou retirada?")
tipo = st.pills("Tipo", ["🛵 Entrega - R$ 5", "🏃 Retirada - grátis"], default="🛵 Entrega - R$ 5", label_visibility="collapsed")
if not tipo:
    tipo = "🛵 Entrega - R$ 5"

endereco = ""
if "Entrega" in tipo:
    endereco = st.text_input("Endereço completo com número e bairro")

st.subheader("Pagamento")
pagamento = st.pills("Pagamento", ["Pix", "Dinheiro", "Cartão na entrega"], default="Pix", label_visibility="collapsed")
if not pagamento:
    pagamento = "Pix"

troco = ""
if pagamento == "Dinheiro":
    troco = st.text_input("Troco para quanto?")

obs = st.text_area("Observação (opcional)")

taxa = 5 if "Entrega" in tipo else 0
total = frangos[frango] * st.session_state.qtd + refris[refri] * qtd_refri + taxa

st.divider()
st.markdown(f"## Total: R$ {total:.2f}".replace(".", ","))

if st.button("✅ Montar pedido", use_container_width=True, type="primary"):
    if not nome or not telefone:
