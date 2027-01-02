import streamlit as st
from urllib.parse import quote
st.title("🍗 Frango Louco")
nome=st.text_input("Nome")
tel=st.text_input("Telefone")
frangos={"Com batata R$35":35,"Sem batata R$30":30}
frango=st.pills("Frango",list(frangos),default="Com batata R$35") or "Com batata R$35"
qtd=st.number_input("Quantidade",1,20,1)
refris={"Sem refri":0,"Coca 2L R$15":15,"Guaraná R$12":12,"Coca lata R$6":6}
refri=st.pills("Refri",list(refris),default="Sem refri") or "Sem refri"
tipo=st.pills("Entrega?",["Entrega R$5","Retirada"],default="Entrega R$5") or "Entrega R$5"
end=st.text_input("Endereço") if "Entrega" in tipo else ""
pag=st.pills("Pagamento",["Pix","Dinheiro","Cartão"],default="Pix") or "Pix"
obs=st.text_area("Observação")
total=frangos[frango]*qtd+refris[refri]+(5 if "Entrega" in tipo else 0)
st.markdown(f"## Total R$ {total:.2f}")
if st.button("Montar pedido",type="primary",use_container_width=True):
    if not nome or not tel:
        st.warning("Preenche nome e telefone")
    elif "Entrega" in tipo and not end:
        st.warning("Preenche o endereço")
    else:
        t=f"Pedido\nNome:{nome}\nTel:{tel}\n{qtd}x {frango}\n{refri}\n{tipo}\nEnd:{end}\nPag:{pag}\nObs:{obs}\nTotal R$ {total:.2f}"
        st.link_button("Enviar no WhatsApp","https://wa.me/5521977163390?text="+quote(t),use_container_width=True)
