
import streamlit as st
import pandas as pd
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
import streamlit.components.v1 as components
import html

from style import apply_calculation_background, show_navigation

# =========================================================
# CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Compte d'épargne",
    page_icon="🏦",
    layout="wide"
)

apply_calculation_background()
show_navigation("Compte d'épargne")

MILLE = Decimal("0.001")
JOURS_BANQUE = 7


def nombre(valeur):
    return Decimal(str(valeur))


def arrondir(valeur):
    return valeur.quantize(MILLE, rounding=ROUND_HALF_UP)


def format_montant(valeur):
    if valeur is None or pd.isna(valeur):
        return ""
    return f"{float(valeur):,.3f}".replace(",", " ").replace(".", ",")


def format_date(jour):
    if jour is None or pd.isna(jour):
        return ""
    return jour.strftime("%d/%m/%Y")


def construire_jours_feries(annee):
    """Jours fériés fixes. Les fêtes religieuses sont modifiables."""

    return pd.DataFrame([
        {"Date": date(annee, 1, 1), "Nom": "Jour de l'An"},
        {"Date": date(annee, 1, 14), "Nom": "Révolution"},
        {"Date": date(annee, 3, 20), "Nom": "Indépendance"},
        {"Date": date(annee, 4, 9), "Nom": "Journée des Martyrs"},
        {"Date": date(annee, 5, 1), "Nom": "Fête du Travail"},
        {"Date": date(annee, 7, 25), "Nom": "Fête de la République"},
        {"Date": date(annee, 8, 13), "Nom": "Fête de la Femme"},
        {"Date": date(annee, 10, 15), "Nom": "Fête de l'Évacuation"},
    ])


def construire_operations(annee):
    return pd.DataFrame([
        {"Date": date(annee, 2, 10), "Source": "Versement en espèces", "Montant": 300.000},
        {"Date": date(annee, 4, 25), "Source": "Retrait en espèces", "Montant": 100.000},
        {"Date": date(annee, 5, 21), "Source": "Versement chèque", "Montant": 650.000},
        {"Date": date(annee, 6, 18), "Source": "Virement ordonné", "Montant": 450.000},
        {"Date": date(annee, 7, 18), "Source": "Versement en espèces", "Montant": 1300.000},
        {"Date": date(annee, 8, 20), "Source": "Retrait en espèces", "Montant": 600.000},
        {"Date": date(annee, 9, 21), "Source": "Versement chèque", "Montant": 2000.000},
        {"Date": date(annee, 10, 10), "Source": "Versement en espèces", "Montant": 80.000},
        {"Date": date(annee, 10, 26), "Source": "Retrait en espèces", "Montant": 350.000},
    ])


def est_bissextile(annee):
    return annee % 400 == 0 or (
        annee % 4 == 0 and annee % 100 != 0
    )


# =========================================================
# TITRE
# =========================================================

st.title("🏦 Calculateur de compte d'épargne")

st.markdown(
    "Ce simulateur calcule les intérêts servis au client, "
    "les retenues fiscales et la valeur acquise du livret "
    "à la fin de chaque trimestre."
)

st.divider()
st.subheader("⚙️ Paramètres financiers")

col_annee, col_ouverture = st.columns(2)

with col_annee:
    annee = int(st.number_input(
        "Année de calcul (N)",
        min_value=1900,
        max_value=2100,
        value=2026,
        step=1
    ))

with col_ouverture:
    date_ouverture = st.date_input(
        "Date d'ouverture du compte",
        value=date(annee, 1, 10),
        min_value=date(annee, 1, 1),
        max_value=date(annee, 12, 31),
        key=f"date_ouverture_{annee}"
    )

col1, col2, col3 = st.columns(3)

with col1:
    taux = nombre(st.number_input(
        "Taux annuel de rémunération (%)",
        min_value=0.0,
        value=2.00,
        step=0.10,
        format="%.2f"
    ))

with col2:
    taux_impot = nombre(st.number_input(
        "Taux d'impôt (%)",
        min_value=0.0,
        max_value=100.0,
        value=20.00,
        step=1.0,
        format="%.2f"
    ))

with col3:
    capital_initial = nombre(st.number_input(
        "Versement initial (TND)",
        min_value=0.0,
        value=70.0,
        step=10.0,
        format="%.3f"
    ))


# =========================================================
# CHOIX DE LA BASE DE CALCUL
# =========================================================

jours_dans_annee = 366 if est_bissextile(annee) else 365

st.divider()
st.subheader("📐 Méthode de calcul des intérêts")

mode_base = st.radio(
    "Choisissez la base de calcul :",
    [
        "Base bancaire (360 jours)",
        "Base réelle (365/366 jours)"
    ],
    horizontal=True
)

if mode_base == "Base bancaire (360 jours)":
    base_annuelle = Decimal("360")
else:
    base_annuelle = Decimal(str(jours_dans_annee))

st.info(
    f"Année sélectionnée : {annee} "
    f"({'bissextile' if jours_dans_annee == 366 else 'non bissextile'}). "
    f"Base de calcul sélectionnée : {base_annuelle} jours."
)


# =========================================================
# JOURS FÉRIÉS
# =========================================================

st.divider()
st.subheader(f"🎉 Jours fériés de l'année {annee}")

st.caption(
    "Les jours fériés fixes sont préremplis. "
    "Ajoutez ou modifiez les fêtes religieuses "
    "(Aïd el-Fitr, Aïd el-Adha, Mouled) selon leurs dates."
)

jours_feries_initial = construire_jours_feries(annee)

jours_feries = st.data_editor(
    jours_feries_initial,
    width=850,
    num_rows="dynamic",
    key=f"jours_feries_{annee}",
    column_config={
        "Date": st.column_config.DateColumn("Date"),
        "Nom": st.column_config.TextColumn("Nom du jour férié")
    },
    hide_index=True
)


# =========================================================
# MOUVEMENTS DU COMPTE
# =========================================================

st.divider()
st.subheader("💰 Mouvements du compte")

operations_initiales = construire_operations(annee)

operations = st.data_editor(
    operations_initiales,
    width=1000,
    num_rows="dynamic",
    key=f"operations_{annee}",
    column_config={
        "Date": st.column_config.DateColumn(
            "Date de l'opération"
        ),
        "Source": st.column_config.SelectboxColumn(
            "Source",
            options=[
                "Versement en espèces",
                "Retrait en espèces",
                "Versement chèque",
                "Virement ordonné"
            ]
        ),
        "Montant": st.column_config.NumberColumn(
            "Montant (TND)",
            min_value=0.0,
            step=10.0,
            format="%.3f"
        )
    },
    hide_index=True
)


# =========================================================
# DATES DE VALEUR
# =========================================================

def calculer_date_valeur(date_operation, source, feries):

    source_min = str(source).lower()

    if "versement" in source_min:
        date_valeur = date_operation + timedelta(
            days=JOURS_BANQUE
        )
        sens = 1
    else:
        date_valeur = date_operation - timedelta(
            days=JOURS_BANQUE
        )
        sens = -1

    while date_valeur in feries:
        date_valeur += timedelta(days=sens)

    return date_valeur


# =========================================================
# CALCUL PRINCIPAL
# =========================================================

def effectuer_calcul():

    feries = set()

    for _, ligne in jours_feries.iterrows():
        if pd.notna(ligne["Date"]):
            feries.add(ligne["Date"])

    date_fin = date(annee, 12, 31)

    evenements = []

    dv_initiale = calculer_date_valeur(
        date_ouverture,
        "Versement initial en espèces",
        feries
    )

    evenements.append({
        "date": dv_initiale,
        "dop": date_ouverture,
        "source": "Versement initial en espèces",
        "montant": capital_initial,
        "type": "credit",
        "capitalisation": False
    })

    for _, ligne in operations.iterrows():

        if (
            pd.isna(ligne["Date"])
            or pd.isna(ligne["Source"])
            or pd.isna(ligne["Montant"])
        ):
            continue

        dop = ligne["Date"]
        source = str(ligne["Source"])
        montant = nombre(ligne["Montant"])

        if montant < 0:
            raise ValueError("Les montants doivent être positifs.")

        if dop < date_ouverture or dop > date_fin:
            raise ValueError(
                "Une opération est située en dehors "
                "de la période du compte."
            )

        dv = calculer_date_valeur(
            dop,
            source,
            feries
        )

        if "versement" in source.lower():
            type_operation = "credit"
        else:
            type_operation = "debit"

        evenements.append({
            "date": dv,
            "dop": dop,
            "source": source,
            "montant": montant,
            "type": type_operation,
            "capitalisation": False
        })

    dates_capitalisation = [
        date(annee, 3, 31),
        date(annee, 6, 30),
        date(annee, 9, 30),
        date(annee, 12, 31)
    ]

    for jour in dates_capitalisation:

        if jour >= dv_initiale:

            evenements.append({
                "date": jour,
                "dop": jour,
                "source": "Capitalisation des intérêts",
                "montant": Decimal("0"),
                "type": "capitalisation",
                "capitalisation": True
            })

    evenements.sort(
        key=lambda e: (
            e["date"],
            1 if e["capitalisation"] else 0
        )
    )

    # Vérification du solde disponible

    solde_test = Decimal("0")

    for evenement in evenements:

        if evenement["type"] == "credit":
            solde_test += evenement["montant"]

        elif evenement["type"] == "debit":
            solde_test -= evenement["montant"]

        if solde_test < 0:
            raise ValueError(
                "Un retrait dépasse le solde disponible du compte."
            )

    # Calcul des intérêts

    solde = Decimal("0")
    interets_bruts_trimestre = Decimal("0")

    lignes = []
    resultats_trimestres = []

    total_nc = Decimal("0")
    total_ic = Decimal("0")
    total_impot = Decimal("0")
    total_jours = 0
    total_capitalise = Decimal("0")

    for i, evenement in enumerate(evenements):

        source = evenement["source"]
        dop = evenement["dop"]
        dv = evenement["date"]
        montant = evenement["montant"]
        type_operation = evenement["type"]

        debit = None
        credit = None
        cap_ic = None

        if type_operation == "capitalisation":

            interets_bruts = interets_bruts_trimestre

            impot_trimestre = (
                interets_bruts
                * taux_impot
                / Decimal("100")
            )

            interets_nets = arrondir(
                interets_bruts - impot_trimestre
            )

            montant = interets_nets
            credit = montant
            cap_ic = montant

            solde += montant
            total_capitalise += montant

            resultats_trimestres.append({
                "Date": format_date(dv),
                "Intérêts bruts (TND)": float(interets_bruts),
                "Impôt (TND)": float(impot_trimestre),
                "Intérêts nets capitalisés (TND)": float(interets_nets),
                "Solde après capitalisation (TND)": float(solde)
            })

            interets_bruts_trimestre = Decimal("0")

        elif type_operation == "credit":

            credit = montant
            solde += montant

        elif type_operation == "debit":

            debit = montant
            solde -= montant

        nj = 0
        nc = Decimal("0")
        ic = Decimal("0")
        impot = Decimal("0")
        ic_net = Decimal("0")

        if i < len(evenements) - 1:

            prochaine_date = evenements[i + 1]["date"]
            nj = (prochaine_date - dv).days

            if nj < 0:
                raise ValueError(
                    "Ordre des dates de valeur incorrect."
                )

            nc = solde * Decimal(nj)

            # FORMULE MODIFIÉE :
            # base bancaire 360 ou base réelle 365/366

            ic = (
                nc * taux
                / (base_annuelle * Decimal("100"))
            )

            impot = (
                ic * taux_impot / Decimal("100")
            )

            ic_net = ic - impot

            total_nc += nc
            total_ic += ic
            total_impot += impot
            total_jours += nj

            interets_bruts_trimestre += ic

        lignes.append({
            "Source": source,
            "Dop": format_date(dop),
            "Dv": format_date(dv),
            "D": debit,
            "C": credit,
            "SD": None,
            "SC": solde,
            "NjC": nj if i < len(evenements) - 1 else None,
            "TxC": taux,
            "NC": nc,
            "IC": ic,
            "TxImpC": taux_impot,
            "ImpC": impot,
            "IC_net": ic_net,
            "Cap_IC": cap_ic
        })

    return (
        lignes,
        resultats_trimestres,
        solde,
        total_nc,
        total_ic,
        total_impot,
        total_jours,
        total_capitalise,
        evenements
    )


# =========================================================
# CONSTRUCTION DU RELEVÉ TEXTE
# =========================================================

def construire_releve(lignes):

    largeur = 126

    separateur = "-" * largeur
    titre = "RELEVE DE COMPTE D'EPARGNE"
    entete = "=" * largeur

    lignes_txt = [
        entete,
        titre.center(largeur),
        entete,
        f"Date d'ouverture     : {format_date(date_ouverture)}",
        f"Taux annuel (TxC)    : {taux:.2f} %",
        f"Base annuelle        : {base_annuelle} jours/an",
        f"Jours de banque (+/-): {JOURS_BANQUE} jours",
        separateur,
        (
            f"{'Source':<27}| {'Dop':<10} | {'Dv':<10} | "
            f"{'Debit (D)':>11} | {'Credit (C)':>11} | "
            f"{'Solde (SC)':>12} | {'NjC':>5} | {'IC':>9}"
        ),
        separateur
    ]

    total_debit = Decimal("0")
    total_credit = Decimal("0")

    for ligne in lignes:

        debit = (
            ligne["D"]
            if ligne["D"] is not None
            else Decimal("0")
        )

        credit = (
            ligne["C"]
            if ligne["C"] is not None
            else Decimal("0")
        )

        total_debit += debit
        total_credit += credit

        source = str(ligne["Source"])[:27]
        dop = ligne["Dop"]
        dv = ligne["Dv"]
        solde = ligne["SC"]

        nj = (
            ligne["NjC"]
            if ligne["NjC"] is not None
            else ""
        )

        ic = ligne["IC"]

        lignes_txt.append(
            f"{source:<27}| {dop:<10} | {dv:<10} | "
            f"{format_montant(debit):>11} | "
            f"{format_montant(credit):>11} | "
            f"{format_montant(solde):>12} | "
            f"{str(nj):>5} | "
            f"{format_montant(ic):>9}"
        )

    lignes_txt.extend([
        separateur,
        (
            f"{'TOTAL':<27}| {'':<10} | {'':<10} | "
            f"{format_montant(total_debit):>11} | "
            f"{format_montant(total_credit):>11} | "
            f"{'':>12} | {'':>5} | {'':>9}"
        ),
        entete
    ])

    return "\n".join(lignes_txt)


# =========================================================
# BOUTON DE CALCUL
# =========================================================

st.divider()

if st.button(
    "🧮 CALCULER ET AFFICHER LES TABLEAUX",
    type="primary",
    width="content"
):

    try:

        (
            lignes,
            resultats_trimestres,
            solde,
            total_nc,
            total_ic,
            total_impot,
            total_jours,
            total_capitalise,
            evenements
        ) = effectuer_calcul()

        st.session_state["resultat_epargne"] = {
            "lignes": lignes,
            "trimestres": resultats_trimestres,
            "solde": solde,
            "total_nc": total_nc,
            "total_ic": total_ic,
            "total_impot": total_impot,
            "total_jours": total_jours,
            "total_capitalise": total_capitalise
        }

        st.success("Calcul effectué avec succès.")

    except Exception as erreur:

        st.error(f"Erreur dans le calcul : {erreur}")

        st.session_state.pop(
            "resultat_epargne",
            None
        )


# =========================================================
# AFFICHAGE DES RÉSULTATS
# =========================================================

if "resultat_epargne" in st.session_state:

    resultat = st.session_state["resultat_epargne"]

    lignes = resultat["lignes"]
    resultats_trimestres = resultat["trimestres"]
    solde = resultat["solde"]
    total_nc = resultat["total_nc"]
    total_ic = resultat["total_ic"]
    total_impot = resultat["total_impot"]
    total_jours = resultat["total_jours"]
    total_capitalise = resultat["total_capitalise"]

    st.divider()
    st.subheader("📋 Tableau détaillé du compte d'épargne")

    colonnes = [
        "Source", "Dop", "Dv", "D", "C", "SD", "SC",
        "NjC", "TxC", "NC", "IC", "TxImpC",
        "ImpC", "IC_net", "Cap_IC"
    ]

    tableau = pd.DataFrame(
        lignes,
        columns=colonnes
    )

    st.dataframe(
        tableau.style.format({
            "D": lambda x: format_montant(x) if pd.notna(x) else "",
            "C": lambda x: format_montant(x) if pd.notna(x) else "",
            "SD": lambda x: format_montant(x) if pd.notna(x) else "",
            "SC": lambda x: format_montant(x) if pd.notna(x) else "",
            "TxC": lambda x: f"{x:.2f} %" if pd.notna(x) else "",
            "NC": lambda x: format_montant(x) if pd.notna(x) else "",
            "IC": lambda x: format_montant(x) if pd.notna(x) else "",
            "TxImpC": lambda x: f"{x:.2f} %" if pd.notna(x) else "",
            "ImpC": lambda x: format_montant(x) if pd.notna(x) else "",
            "IC_net": lambda x: format_montant(x) if pd.notna(x) else "",
            "Cap_IC": lambda x: format_montant(x) if pd.notna(x) else ""
        }),
        width=1200,
        hide_index=True
    )

    # =====================================================
    # RÉCAPITULATIF TRIMESTRIEL
    # =====================================================

    st.divider()
    st.subheader("📊 Récapitulatif simplifié des capitalisations")

    tableau_trim = pd.DataFrame(resultats_trimestres)

    st.dataframe(
        tableau_trim.style.format({
            "Intérêts bruts (TND)": "{:.3f}",
            "Impôt (TND)": "{:.3f}",
            "Intérêts nets capitalisés (TND)": "{:.3f}",
            "Solde après capitalisation (TND)": "{:.3f}"
        }),
        width=1000,
        hide_index=True
    )

    # =====================================================
    # RÉSULTAT FINAL
    # =====================================================

    st.divider()
    st.subheader(f"💵 Résultat final au 31/12/{annee}")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Intérêts bruts",
        f"{format_montant(total_ic)} TND"
    )

    c2.metric(
        "Impôt total",
        f"{format_montant(total_impot)} TND"
    )

    c3.metric(
        "Intérêts nets capitalisés",
        f"{format_montant(total_capitalise)} TND"
    )

    st.markdown(
        f"""
        <div style="
            background: rgba(220,245,225,0.92);
            border-radius: 18px;
            padding: 18px;
            text-align: center;
            margin-top: 16px;
            max-width: 760px;
            margin-left: auto;
            margin-right: auto;
        ">
            <h3 style="color:#16803c;">
                VALEUR ACQUISE AU 31/12/{annee}
            </h3>
            <h1 style="color:#16803c;font-size:36px;margin:0;">
                {format_montant(solde)} TND
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.expander("Voir les informations de contrôle"):

        st.write(
            f"Nombre total de jours rémunérés : {total_jours}"
        )

        st.write(
            f"Base annuelle utilisée : {base_annuelle} jours"
        )

        st.write(
            f"Total des nombres de jours-capital : "
            f"{format_montant(total_nc)}"
        )

        st.write(
            f"Total des intérêts bruts : "
            f"{format_montant(total_ic)} TND"
        )

        st.write(
            f"Total de l'impôt : "
            f"{format_montant(total_impot)} TND"
        )

        st.write(
            f"Total des intérêts nets capitalisés : "
            f"{format_montant(total_capitalise)} TND"
        )

    # =====================================================
    # RELEVÉ IMPRIMABLE
    # =====================================================

    st.divider()
    st.subheader("🖨️ Relevé du compte d'épargne")

    st.caption(
        "Utilisez le bouton Imprimer dans l'aperçu "
        "pour imprimer le relevé ou l'enregistrer en PDF."
    )

    releve = construire_releve(lignes)

    with st.expander("Aperçu du relevé", expanded=True):
        st.code(releve, language=None)

    releve_html = html.escape(releve)

    document_impression = f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
      <meta charset="UTF-8">
      <style>
        body {{
            font-family: Arial, sans-serif;
            padding: 12px;
            color: #111;
        }}
        button {{
            padding: 10px 18px;
            margin-bottom: 12px;
            cursor: pointer;
        }}
        pre {{
            font-family: Consolas, monospace;
            font-size: 11px;
            white-space: pre;
        }}
        @media print {{
          button {{ display: none; }}
          body {{ padding: 0; }}
        }}
      </style>
    </head>
    <body>
      <button onclick="window.print()">
        🖨️ Imprimer le relevé
      </button>
      <pre>{releve_html}</pre>
    </body>
    </html>
    """

    components.html(
        document_impression,
        height=520,
        scrolling=True
    )

    st.download_button(
        "📥 Télécharger le relevé (TXT)",
        data=releve,
        file_name=f"releve_epargne_{annee}.txt",
        mime="text/plain",
        width="content"
    )

    csv = tableau.to_csv(
        index=False,
        sep=";",
        decimal=","
    )

    st.download_button(
        label="📥 Télécharger le tableau détaillé (CSV)",
        data=csv.encode("utf-8-sig"),
        file_name=f"compte_epargne_{annee}.csv",
        mime="text/csv",
        width="content"
    )
