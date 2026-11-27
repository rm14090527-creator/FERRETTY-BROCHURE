import streamlit as st

st.set_page_config(page_title="Ferretty · Catálogo", page_icon="icon-512.png", layout="wide")

catalogo = st.Page("paginas/catalogo.py", title="Catálogo", icon=":material/menu_book:", default=True)
fichas = st.Page("paginas/fichas.py", title="Fichas técnicas", icon=":material/description:")

st.navigation([catalogo, fichas], position="top").run()
