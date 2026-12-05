
import streamlit as st
from datetime import date
from dateutil.relativedelta import relativedelta
from style import apply_calculation_background, show_navigation

st.set_page_config(
    page_title="Intérêts composés",
    page_icon="📈",
    layout="wide"
)

apply_calculation_background()
show_navigation("Intérêts composés")

st.title("📈 Calculateur d'intérêts composés")

st.write("Calculez le capital final de votre placement avec des intérêts composés.")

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
# BASE ANNUELLE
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
# PÉRIODE DE CAPITALISATION
# =====================================================

st.subheader("🔄 Période de capitalisation")

periode = st.selectbox(
    "À quelle fréquence les intérêts sont-ils capitalisés ?",
    [
        "Annuelle",
        "Semestrielle",
        "Trimestrielle",
        "Mensuelle",
        "Quotidienne"
    ]
)

frequences = {
    "Annuelle": 1,
    "Semestrielle": 2,
    "Trimestrielle": 4,
    "Mensuelle": 12,
    "Quotidienne": base
}

frequence = frequences[periode]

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
            key="debut_mois_compose"
        )

    with col2:
        date_fin = st.date_input(
            "Date de fin",
            value=date.today() + relativedelta(months=1),
            key="fin_mois_compose"
        )

    jours = (date_fin - date_debut).days

elif mode == "Nombre d'années":

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        date_debut = st.date_input(
            "Date de début",
            value=date.today(),
            key="debut_annees_compose"
        )

    with col2:
        date_fin = st.date_input(
            "Date de fin",
            value=date.today() + relativedelta(years=1),
            key="fin_annees_compose"
        )

    jours = (date_fin - date_debut).days

else:

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        date_depot = st.date_input(
            "Date de dépôt",
            value=date.today(),
            key="date_depot_compose"
        )

    with col2:
        date_retrait = st.date_input(
            "Date de retrait",
            value=date.today() + relativedelta(months=1),
            key="date_retrait_compose"
        )

    jours = (date_retrait - date_depot).days

# =====================================================
# CALCUL
# =====================================================

calculer = st.button(
    "CALCULER",
    use_container_width=True
)

if calculer:

    if jours < 0:

        st.error(
            "La date de fin doit être après la date de début."
        )

    else:

        # Taux proportionnel par période
        taux_periodique = (taux / 100) / frequence

        # Durée exprimée en années selon la base choisie
        duree_annees = jours / base

        # Nombre de périodes de capitalisation
        nombre_periodes = duree_annees * frequence

        # Calcul du capital final
        capital_final = capital * (
            1 + taux_periodique
        ) ** nombre_periodes

        interets = capital_final - capital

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

            st.write("**Formule des intérêts composés :**")

            st.latex(
                r"C_n = C_0(1+i)^n"
            )

            st.write(f"Capital initial : {capital:,.3f} TND")
            st.write(f"Taux annuel : {taux:.2f} %")
            st.write(f"Base annuelle : {base} jours")
            st.write(f"Durée : {jours} jours")
            st.write(f"Fréquence : {periode}")
            st.write(f"Nombre de périodes par an : {frequence}")

            st.write(
                f"Taux périodique : {taux_periodique * 100:.6f} %"
            )

            st.write(
                f"Durée en années : {duree_annees:.6f}"
            )

            st.write(
                f"Nombre de périodes : {nombre_periodes:.6f}"
            )

            st.write(
                f"Intérêts obtenus : {interets:,.3f} TND"
            )

            st.write(
                f"Capital final : {capital_final:,.3f} TND"
            )

st.caption(
    "La base annuelle choisie (360, 365 ou 366 jours) "
    "sert à convertir la durée en années. "
    "La capitalisation est calculée selon la fréquence sélectionnée."
)
