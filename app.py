from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Ferretty · Catálogo", page_icon="icon-512.png", layout="wide")

# Oculta los menús de Streamlit y quita márgenes para que el catálogo ocupe toda la pantalla
st.markdown("""
<style>
#MainMenu, header, footer {visibility: hidden;}
.block-container {padding: 0 !important; max-width: 100% !important;}
.stApp {background: #1d4f9a;}
</style>
""", unsafe_allow_html=True)

st.iframe(Path(__file__).with_name("catalogo.html"), height=860)
