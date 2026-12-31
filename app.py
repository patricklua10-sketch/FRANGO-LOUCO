import streamlit as st
import urllib.parse

st.title("🍗 FRANGO LOUCO")

nome = st.text_input("Nome do cliente")
telefone = st.text_input("Telefone para contato")
telefone2 = st.text_input("Segundo número (opcional)")

frango = st.radio("Escolha o frango", [
    "Frango com batata e farofa - R$ 35",
    "Frango simples com farofa - R$ 32"
])
preco_frango = 35 if "batata" in frango else 32

refri = st.radio("Refrigerante", [
    "Nenhum - R$ 0",
    "Coca-Cola retornável - R$ 9",
    "Fanta 2 litros - R$ 12",
    "Coca-Cola 2 litros - R$ 15"
])
precos = {"Nenhum": 0, "Coca-Cola retornável": 9, "Fanta 2 litros": 12, "Coca-Cola 2 litros": 15}
nome_refri = refri.split(" - ")[0]
preco_refri = precos[nome_refri]

obs = st.text_input("Observação do pedido (opcional)")

entrega = st.radio("Entrega ou retirada?", ["Entrega", "Retirar no local"])
taxa = 5 if entrega == "Entrega" else 0
endereco = ""
apartamento = ""
referencia = ""
if entrega == "Entrega":
    endereco = st.text_input("Endereço de entrega")
    tipo = st.radio("É casa ou apartamento?", ["Casa", "Apartamento"])
    if tipo == "Apartamento":
        apartamento = st.text_input("Bloco e apartamento")
    referencia = st.text_input("Ponto de referência (opcional)")

pagamento = st.radio("Forma de pagamento", ["Dinheiro", "Pix", "Cartão"])
troco = 0
if pagamento == "Dinheiro":
    if st.checkbox("Precisa de troco?"):
        valor = st.number_input("Troco para quanto? R$", min_value=0, step=1)
        troco = valor

total = preco_frango + preco_refri + taxa
st.subheader(f"Total: R$ {total},00")

if st.button("Montar pedido"):
    resumo = f"""=== FRANGO LOUCO ===
Cliente: {nome}
Telefone: {telefone}
{frango}
{refri}
Taxa de entrega: R$ {taxa},00
Total: R$ {total},00
Pagamento: {pagamento}
Entrega: {entrega}
Endereço: {endereco} {apartamento}
Referência: {referencia}
Observação: {obs}
Tempo de espera: 30 a 45 minutos"""
    st.text(resumo)
    link = "https://wa.me/5521999999999?text=" + urllib.parse.quote(resumo)
    st.markdown(f"[Enviar pedido no WhatsApp]({link})")
