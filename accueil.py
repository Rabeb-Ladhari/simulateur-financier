
import streamlit as st

from style import apply_home_background

st.set_page_config(
    page_title="Simulateur financier",
    page_icon="💰",
    layout="wide"
)

# Arrière-plan
apply_home_background()

# Titre
st.markdown(
    "<h1 style='font-size: 48px; margin-bottom: 5px;'>SIMULATEUR FINANCIER</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='font-size: 26px; margin-top: 0px; margin-bottom: 5px;'>Bienvenue sur votre espace financier</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='font-size: 20px; margin-top: 0px; margin-bottom: 8px;'>Choisissez le service que vous souhaitez utiliser.</h3>",
    unsafe_allow_html=True
)

# Première ligne
col1, col2 = st.columns(2, gap="small")

with col1:
    if st.button(
        "📈 INTÉRÊTS SIMPLES",
        key="btn_interets_simples",
        use_container_width=True
    ):
        st.switch_page("pages/3_Interets_Simples.py")

with col2:
    if st.button(
        "📊 INTÉRÊTS COMPOSÉS",
        key="btn_interets_composes",
        use_container_width=True
    ):
        st.switch_page("pages/4_Interets_Composes.py")

# Deuxième ligne
col3, col4 = st.columns(2, gap="small")

with col3:
    if st.button(
        "🏦 COMPTE COURANT",
        key="btn_compte_courant",
        use_container_width=True
    ):
        st.switch_page("pages/1_Compte_Courant.py")

with col4:
    if st.button(
        "💳 COMPTE D'ÉPARGNE",
        key="btn_compte_epargne",
        use_container_width=True
    ):
        st.switch_page("pages/2_Compte_Epargne.py")
