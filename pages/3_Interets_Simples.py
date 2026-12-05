
import streamlit as st
from datetime import date
from dateutil.relativedelta import relativedelta
from style import apply_calculation_background, show_navigation

st.set_page_config(
    page_title="Intérêts simples",
    page_icon="📈",
    layout="wide"
)

apply_calculation_background()
show_navigation("Intérêts simples")

st.title("📈 Calculateur d'intérêts simples")
st.write("Calculez le capital final de votre placement.")

# =====================================================
# CAPITAL ET TAUX
# =====================================================

col1, col2 = st.columns(2, gap="medium")

with col1:
    capital = st.number_input(
        "Capital initial (TND)",
        min_value=0.01,
        value=10000.0,
        step=100.0
    )

with col2:
    taux = st.number_input(
        "Taux annuel (%)",
        min_value=0.0,
        value=5.0,
        step=0.1
    )

# =====================================================
# CHOIX DE LA BASE ANNUELLE
# =====================================================

st.subheader("📐 Base de calcul annuelle")

base = st.radio(
    "Choisissez la base annuelle :",
    [360, 365, 366],
    format_func=lambda x: f"{x} jours",
    horizontal=True,
    index=1
)

# =====================================================
# CHOIX DE LA DURÉE
# =====================================================

st.subheader("⏳ Durée du placement")

mode = st.radio(
    "Comment souhaitez-vous saisir la durée ?",
    [
        "Nombre de jours",
        "Nombre de mois",
        "Nombre d'années",
        "Date de dépôt et date de retrait"
    ],
    horizontal=False
)

# =====================================================
# SAISIE DE LA DURÉE
# =====================================================

jours = 0

if mode == "Nombre de jours":

    jours = st.number_input(
        "Nombre de jours",
        min_value=0,
        value=365,
        step=1
    )

    jours = int(jours)

elif mode == "Nombre de mois":

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        date_debut = st.date_input(
            "Date de début",
            value=date.today(),
            key="debut_mois"
        )

    with col2:
        date_fin = st.date_input(
            "Date de fin",
            value=date.today() + relativedelta(months=1),
            key="fin_mois"
        )

    jours = (date_fin - date_debut).days

    if date_fin >= date_debut:
        st.info(
            f"Durée réelle : {relativedelta(date_fin, date_debut).years} année(s), "
            f"{relativedelta(date_fin, date_debut).months} mois et "
            f"{(date_fin - date_debut).days} jours au total."
        )

elif mode == "Nombre d'années":

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        date_debut = st.date_input(
            "Date de début",
            value=date.today(),
            key="debut_annees"
        )

    with col2:
        date_fin = st.date_input(
            "Date de fin",
            value=date.today() + relativedelta(years=1),
            key="fin_annees"
        )

    jours = (date_fin - date_debut).days

else:

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        date_depot = st.date_input(
            "Date de dépôt",
            value=date.today(),
            key="date_depot"
        )

    with col2:
        date_retrait = st.date_input(
            "Date de retrait",
            value=date.today() + relativedelta(months=1),
            key="date_retrait"
        )

    jours = (date_retrait - date_depot).days

# =====================================================
# BOUTON CALCULER
# =====================================================

calculer = st.button(
    "CALCULER",
    use_container_width=True
)

# =====================================================
# CALCUL DES INTÉRÊTS SIMPLES
# =====================================================

if calculer:

    if jours < 0:

        st.error(
            "La date de fin doit être après la date de début."
        )

    else:

        interets = capital * (taux / 100) * jours / base

        capital_final = capital + interets

        # =============================================
        # RÉSULTATS
        # =============================================

        st.divider()
        st.subheader("📊 Résultats")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Durée",
            f"{jours} jours"
        )

        col2.metric(
            "Intérêts obtenus",
            f"{interets:,.3f} TND"
        )

        col3.metric(
            "Capital final",
            f"{capital_final:,.3f} TND"
        )

        st.success(
            f"Votre capital final est de {capital_final:,.3f} TND"
        )

        # =============================================
        # DÉTAIL DU CALCUL
        # =============================================

        with st.expander("Voir le détail du calcul"):

            st.write("**Formule des intérêts simples :**")

            st.latex(
                r"I = \frac{C \\times t \\times n}{100 \\times B}"
            )

            st.write(f"Capital initial : {capital:,.3f} TND")
            st.write(f"Taux annuel : {taux:.2f} %")
            st.write(f"Nombre de jours : {jours}")
            st.write(f"Base annuelle : {base} jours")

            st.write(
                f"Intérêts = {capital:,.3f} × {taux:.2f} × "
                f"{jours} / (100 × {base})"
            )

            st.write(f"Intérêts = {interets:,.3f} TND")

            st.write(
                f"Capital final = {capital:,.3f} + "
                f"{interets:,.3f}"
            )

            st.write(
                f"Capital final = {capital_final:,.3f} TND"
            )

st.caption(
    "Les durées saisies avec des dates utilisent le calendrier réel. "
    "La base annuelle choisie (360, 365 ou 366 jours) "
    "est utilisée pour le calcul des intérêts."
)
