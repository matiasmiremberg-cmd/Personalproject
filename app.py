import streamlit as st

st.title("Mi Proyecto")

numero = st.number_input("Escribe un número")

if st.button("Calcular"):
    st.write(numero * 2)
