import streamlit as st
from urllib.parse import quote
st.image("IMG-20270101-WA6841.jpg",use_container_width=True)
st.title("🍗 Frango Louco")
with st.form("pedido"):
 nome=st.text_input("Nome")
 tel=st.text_input("Telefone")
 st.subheader("Escolha o frango")
 c1,c2=st.columns(2)
 c1.image("IMG-20270101-WA4219.jpg",caption="Sem batata - R$30",use_container_width=True)
 c2.image("IMG-20270101-WA7375.jpg",caption="Com batata - R$40",use_container_width=True)
 frango=st.pills("Frango",["Sem batata - R$30","Com batata - R$40"],default="Sem batata - R$30",label_visibility="collapsed")
 qtd=st.number_input("Quantidade",1,20,1)
 st.subheader("Refrigerante")
 c1,c2,c3=st.columns(3)
 c1.image("IMG-20270101-WA0750.jpg",caption="Coca 2L - R$15",use_container_width=True)
 c2.image("IMG-20270101-WA3959.jpg",caption="Guaraná 2L - R$12",use_container_width=True)
 c3.image("IMG-20270101-WA7831.jpg",caption="Fanta 2L - R$12",use_container_width=True)
 refri=st.pills("Refrigerante",["Nenhum","Coca 2L - R$15","Guaraná 2L - R$12","Fanta 2L - R$12"],default="Nenhum",label_visibility="collapsed")
 entrega=st.pills("Entrega ou retirada?",["Entrega","Retirada"],default="Entrega")
 end=st.text_input("Endereço (se for entrega)")
 pag=st.pills("Pagamento",["Pix","Dinheiro","Cartão"],default="Pix")
 troco=st.text_input("Troco para quanto? (se for dinheiro)")
 obs=st.text_input("Observação")
 ok=st.form_submit_button("✅ Confirmar pedido")
if ok:
 pf=40 if "Com" in frango else 30
 pr={"Nenhum":0,"Coca 2L - R$15":15,"Guaraná 2L - R$12":12,"Fanta 2L - R$12":12}[refri]
 total=pf*qtd+pr
 st.subheader(f"Total: R$ {total:.2f}")
 t=f"Pedido Frango Louco\nNome:{nome}\nTel:{tel}\nFrango:{frango} x{qtd}\nRefri:{refri}\n{entrega} {end}\nPag:{pag}\nTroco:{troco}\nObs:{obs}\nTotal:R$ {total:.2f}"
 st.link_button("📲 Enviar no WhatsApp",f"https://wa.me/5521977163390?text={quote(t)}")
