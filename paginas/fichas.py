import json
from pathlib import Path
from urllib.parse import quote
import streamlit as st

RAIZ = Path(__file__).parent.parent
PRODUCTOS = json.loads((RAIZ / "data" / "productos.json").read_text(encoding="utf-8"))
WSP = "https://wa.me/51998337636?text="

st.markdown("<style>#MainMenu, footer {visibility: hidden;}</style>", unsafe_allow_html=True)
st.title("Fichas técnicas")
completas = sum(p["estado"] == "Completa" for p in PRODUCTOS)
st.caption(f"{len(PRODUCTOS)} productos · {completas} fichas completas del fabricante · Ferretty E.I.R.L.")

categorias = ["Todas"] + sorted({f'{p["categoria_codigo"]} · {p["categoria"]}' for p in PRODUCTOS})
c1, c2, c3 = st.columns([2, 2, 1])
cat = c1.selectbox("Categoría", categorias)
buscar = c2.text_input("Buscar", placeholder="Producto, marca o modelo")
solo = c3.toggle("Solo completas")

def coincide(p):
    if cat != "Todas" and not cat.startswith(p["categoria_codigo"]):
        return False
    if solo and p["estado"] != "Completa":
        return False
    texto = " ".join([p["codigo"], p["nombre"], p["marca"], p["modelo"], p["tipo"]]).lower()
    return buscar.lower() in texto

lista = [p for p in PRODUCTOS if coincide(p)]
if not lista:
    st.info("No hay productos con ese filtro.")

for i in range(0, len(lista), 3):
    cols = st.columns(3)
    for col, p in zip(cols, lista[i:i + 3]):
        with col.container(border=True):
            st.image(str(RAIZ / p["imagen"]), use_container_width=True)
            st.caption(f'{p["codigo"]} · {p["categoria"]}')
            st.subheader(p["nombre"])
            st.write(f'**{p["marca"] or "Marca por confirmar"}**' + (f' · {p["modelo"]}' if p["modelo"] else ""))
            st.write(p["tipo"])
            with st.expander("Ver ficha técnica", expanded=False):
                if p["especificaciones"]:
                    st.table({"Característica": [s["campo"] for s in p["especificaciones"]],
                              "Valor": [s["valor"] for s in p["especificaciones"]]})
                st.caption(f'Fuente: {p["fuente"]}')
                if p["estado"] != "Completa":
                    st.warning("Ficha del fabricante pendiente. Pídela por WhatsApp.")
            msg = f'Hola Ferretty, quisiera la ficha técnica y precio de: {p["nombre"]} ({p["codigo"]})'
            st.link_button("Cotizar por WhatsApp", WSP + quote(msg), use_container_width=True)
