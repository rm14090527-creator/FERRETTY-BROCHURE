from pathlib import Path
import streamlit as st

st.markdown("""
<style>
#MainMenu, footer {visibility: hidden;}
.block-container {padding: 0 !important; max-width: 100% !important;}
.stApp {background: #1d4f9a;}
</style>
""", unsafe_allow_html=True)

st.iframe(Path(__file__).parent.parent / "catalogo.html", height=860)
