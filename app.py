import streamlit as st
from urllib.parse import quote
st.image("IMG-20270101-WA6841.jpg",use_container_width=True)
st.title("🍗 Frango Louco")
nome=st.text_input("Nome")
tel=st.text_input("Telefone")
frango=st.pills("Frango",["Sem batata - R$30","Com batata - R$40"],default="Sem batata - R$30")
qtd=st.number_input("Quantidade",1,20,1)
refri=st.pills("Refrigerante",["Nenhum","Coca 2L - R$15","Guaraná 2L - R$12","Fanta 2L - R$12"],default="Nenhum")
entrega=st.pills("Entrega ou retirada?",["Entrega","Retirada"],default="Entrega")
end=st.text_input("Endereço") if entrega=="Entrega" else ""
pag=st.pills("Pagamento",["Pix","Dinheiro","Cartão"],default="Pix")
troco=st.text_input("Troco para quanto?") if pag=="Dinheiro" else ""
obs=st.text_input("Observação")
pf=40 if "Com" in frango else 30
pr={"Nenhum":0,"Coca 2L - R$15":15,"Guaraná 2L - R$12":12,"Fanta 2L - R$12":12}[refri]
total=pf*qtd+pr
st.subheader(f"Total: R$ {total:.2f}")
t=f"Pedido Frango Louco\nNome:{nome}\nTel:{tel}\nFrango:{frango} x{qtd}\nRefri:{refri}\n{entrega} {end}\nPag:{pag}\nTroco:{troco}\nObs:{obs}\nTotal:R$ {total:.2f}"
st.link_button("📲 Enviar no WhatsApp",f"https://wa.me/5521999999999?text={quote(t)}")
