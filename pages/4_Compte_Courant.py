
import streamlit as st
import pandas as pd
from datetime import date, timedelta
from style import apply_calculation_background, show_navigation

st.set_page_config(
    page_title="Compte courant",
    page_icon="🏦",
    layout="wide"
)

apply_calculation_background()
show_navigation("Compte courant")

st.title("🏦 Compte courant")
st.write("Calcul du solde, des nombres débiteurs et des agios.")

# =====================================================
# 1. PARAMÈTRES
# =====================================================

st.subheader("1. Paramètres du compte")

annee = int(st.number_input(
    "Année de l'exercice",
    min_value=1900,
    max_value=2100,
    value=2025,
    step=1
))

col1, col2 = st.columns(2)

with col1:
    date_debut = st.date_input(
        "Date du solde initial",
        value=date(annee, 6, 30),
        key=f"debut_{annee}"
    )

with col2:
    date_fin = st.date_input(
        "Date de fin",
        value=date(annee, 9, 30),
        key=f"fin_{annee}"
    )

solde_initial = st.number_input(
    "Solde initial (TND)",
    value=5000.0,
    step=100.0,
    format="%.3f"
)

jours_banque = st.number_input(
    "Jours de banque",
    min_value=0,
    max_value=30,
    value=1
)

base = st.selectbox("Base annuelle", [360, 365])

# =====================================================
# 2. TAUX ET COMMISSIONS
# =====================================================

st.markdown("---")
st.subheader("2. Taux et commissions")

col1, col2, col3 = st.columns(3)

with col1:
    majoration = st.number_input(
        "Majoration du TMM (%)",
        min_value=0.0,
        value=4.0,
        step=0.1
    )

with col2:
    taux_cpfd = st.number_input(
        "Commission de plus fort découvert (%)",
        min_value=0.0,
        value=0.05,
        step=0.01,
        format="%.3f"
    )

with col3:
    taux_cd = st.number_input(
        "Commission de débit (%)",
        min_value=0.0,
        value=0.03,
        step=0.01,
        format="%.3f"
    )

# =====================================================
# 3. TABLEAU DES TMM
# =====================================================

st.markdown("---")
st.subheader("3. TMM selon les périodes")

tmm_initial = pd.DataFrame([
    {
        "Date début": date(annee, 7, 1),
        "Date fin": date(annee, 7, 31),
        "TMM (%)": 4.52
    },
    {
        "Date début": date(annee, 8, 1),
        "Date fin": date(annee, 8, 31),
        "TMM (%)": 4.61
    },
    {
        "Date début": date(annee, 9, 1),
        "Date fin": date(annee, 9, 30),
        "TMM (%)": 4.52
    }
])

cle_tmm = f"tmm_{annee}"

if cle_tmm not in st.session_state:
    st.session_state[cle_tmm] = tmm_initial

tmm = st.data_editor(
    st.session_state[cle_tmm],
    num_rows="dynamic",
    use_container_width=True,
    hide_index=True,
    key=f"editeur_tmm_{annee}",
    column_config={
        "Date début": st.column_config.DateColumn(
            "Date début",
            format="DD/MM/YYYY"
        ),
        "Date fin": st.column_config.DateColumn(
            "Date fin",
            format="DD/MM/YYYY"
        ),
        "TMM (%)": st.column_config.NumberColumn(
            "TMM (%)",
            min_value=0.0,
            format="%.3f"
        )
    }
)

st.session_state[cle_tmm] = tmm

# =====================================================
# 4. MOUVEMENTS DU COMPTE
# =====================================================

st.markdown("---")
st.subheader("4. Mouvements du compte")

operations_initiales = pd.DataFrame([
    [date(annee, 7, 7), "Virement réalisé par la société", "Débit", 8000.0],
    [date(annee, 7, 9), "Remise de chèque à l'encaissement", "Crédit", 10000.0],
    [date(annee, 8, 4), "Effet domicilié", "Débit", 27000.0],
    [date(annee, 8, 9), "Versement chèque", "Crédit", 10000.0],
    [date(annee, 8, 16), "Retrait en espèces", "Débit", 25000.0],
    [date(annee, 8, 16), "Versement chèque", "Crédit", 36000.0],
    [date(annee, 9, 3), "Effet domicilié", "Débit", 9000.0],
    [date(annee, 9, 15), "Virement ordonné par la société", "Débit", 3000.0],
    [date(annee, 9, 17), "Versement en espèces", "Crédit", 10000.0],
    [date(annee, 9, 29), "Versement en espèces", "Crédit", 13000.0],
    [date(annee, 9, 30), "Effet domicilié", "Débit", 6000.0]
], columns=["Date", "Libellé", "Nature", "Montant"])

cle_operations = f"operations_{annee}"

if cle_operations not in st.session_state:
    st.session_state[cle_operations] = operations_initiales

operations = st.data_editor(
    st.session_state[cle_operations],
    num_rows="dynamic",
    use_container_width=True,
    hide_index=True,
    key=f"editeur_operations_{annee}",
    column_config={
        "Date": st.column_config.DateColumn(
            "Date de l'opération",
            format="DD/MM/YYYY"
        ),
        "Libellé": st.column_config.TextColumn("Libellé"),
        "Nature": st.column_config.SelectboxColumn(
            "Nature",
            options=["Débit", "Crédit"]
        ),
        "Montant": st.column_config.NumberColumn(
            "Montant (TND)",
            min_value=0.0,
            format="%.3f"
        )
    }
)

st.session_state[cle_operations] = operations

# =====================================================
# 5. FONCTIONS
# =====================================================

def date_valeur(dop, nature):
    if nature == "Crédit":
        return dop + timedelta(days=int(jours_banque))
    return dop - timedelta(days=int(jours_banque))


def trouver_taux(d):
    for _, ligne in tmm.iterrows():
        if pd.isna(ligne["Date début"]) or pd.isna(ligne["Date fin"]):
            continue

        debut = pd.to_datetime(ligne["Date début"]).date()
        fin = pd.to_datetime(ligne["Date fin"]).date()

        if debut <= d <= fin:
            return float(ligne["TMM (%)"]) + majoration

    return None


# =====================================================
# 6. CALCUL ET CONSTRUCTION DU TABLEAU
# =====================================================

if st.button("🧮 CALCULER ET AFFICHER LE TABLEAU", type="primary",
             use_container_width=True):

    erreurs = []

    if date_debut >= date_fin:
        erreurs.append("La date de fin doit être après la date initiale.")

    mouvements = []

    for i, ligne in operations.iterrows():

        if pd.isna(ligne["Date"]) or pd.isna(ligne["Montant"]):
            continue

        dop = pd.to_datetime(ligne["Date"]).date()
        nature = ligne["Nature"]
        montant = float(ligne["Montant"])

        if nature not in ["Débit", "Crédit"]:
            erreurs.append(f"Nature incorrecte à la ligne {i + 1}.")
            continue

        if montant < 0:
            erreurs.append(f"Montant négatif à la ligne {i + 1}.")
            continue

        if dop <= date_debut or dop > date_fin:
            erreurs.append(
                f"Date incorrecte pour l'opération : {ligne['Libellé']}."
            )
            continue

        dv = date_valeur(dop, nature)

        if dv < date_debut:
            erreurs.append("Une date de valeur est antérieure au solde initial.")
            continue

        mouvements.append({
            "Source": str(ligne["Libellé"]),
            "Dop": dop,
            "Dv": dv,
            "Débit": montant if nature == "Débit" else 0.0,
            "Crédit": montant if nature == "Crédit" else 0.0,
            "Montant signé": -montant if nature == "Débit" else montant
        })

    # Vérification de la couverture des TMM
    if not erreurs:
        for jour in [date_debut + timedelta(days=1), date_fin]:
            if trouver_taux(jour) is None:
                erreurs.append(
                    f"Aucun TMM défini pour le {jour.strftime('%d/%m/%Y')}."
                )

    if erreurs:
        for erreur in erreurs:
            st.error(erreur)

    else:

        mouvements.sort(key=lambda x: (x["Dv"], x["Dop"]))

        # Toutes les dates où le solde ou le taux change
        dates_evenements = {m["Dv"] for m in mouvements}

        for _, ligne in tmm.iterrows():
            if pd.isna(ligne["Date début"]) or pd.isna(ligne["Date fin"]):
                continue

            debut = pd.to_datetime(ligne["Date début"]).date()
            fin = pd.to_datetime(ligne["Date fin"]).date()

            if date_debut < debut <= date_fin:
                dates_evenements.add(debut)

            if date_debut < fin < date_fin:
                dates_evenements.add(fin + timedelta(days=1))

        dates_evenements.add(date_fin + timedelta(days=1))
        dates_evenements = sorted(dates_evenements)

        solde = float(solde_initial)
        plus_fort_decouvert = max(0.0, -solde)

        total_interets = 0.0
        total_nombres = 0.0
        total_jours_crediteurs = 0
        total_jours_debiteurs = 0

        total_debits = sum(m["Débit"] for m in mouvements)
        total_credits = sum(m["Crédit"] for m in mouvements)

        tableau = []

        # Première ligne : solde initial
        tableau.append({
            "Source": "Solde créditeur initial" if solde >= 0 else "Solde débiteur initial",
            "Dop": date_debut,
            "Dv": date_debut + timedelta(days=1),
            "D": 0.0,
            "C": 0.0,
            "SD": abs(solde) if solde < 0 else 0.0,
            "SC": solde if solde > 0 else 0.0,
            "NjC": 0,
            "NjD": 0,
            "TxD": None,
            "ND": 0.0,
            "ID": 0.0,
            "CPFD": 0.0,
            "CD": 0.0
        })

        # Regroupement des opérations par date de valeur
        evenements = {}

        for m in mouvements:
            evenements.setdefault(m["Dv"], []).append(m)

        curseur = date_debut + timedelta(days=1)

        for jour in dates_evenements:

            if jour <= curseur:
                # Application des opérations à la date du jour
                for m in evenements.get(jour, []):
                    solde += m["Montant signé"]

                    plus_fort_decouvert = max(
                        plus_fort_decouvert,
                        max(0.0, -solde)
                    )

                    tableau.append({
                        "Source": m["Source"],
                        "Dop": m["Dop"],
                        "Dv": m["Dv"],
                        "D": m["Débit"],
                        "C": m["Crédit"],
                        "SD": abs(solde) if solde < 0 else 0.0,
                        "SC": solde if solde > 0 else 0.0,
                        "NjC": 0,
                        "NjD": 0,
                        "TxD": None,
                        "ND": 0.0,
                        "ID": 0.0,
                        "CPFD": 0.0,
                        "CD": 0.0
                    })

                continue

            # Calcul de la période entre deux événements
            fin_intervalle = jour
            nombre_jours = (fin_intervalle - curseur).days

            if nombre_jours > 0:

                taux = trouver_taux(curseur)

                if taux is None:
                    st.error(
                        "TMM manquant pour le "
                        + curseur.strftime("%d/%m/%Y")
                    )
                    st.stop()

                if solde > 0:
                    njc = nombre_jours
                    njd = 0
                    nd = 0.0
                    id_periode = 0.0
                    total_jours_crediteurs += nombre_jours

                elif solde < 0:
                    njc = 0
                    njd = nombre_jours
                    nd = abs(solde) * nombre_jours
                    id_periode = nd * taux / 100 / base
                    total_jours_debiteurs += nombre_jours
                    total_nombres += nd
                    total_interets += id_periode

                else:
                    njc = 0
                    njd = 0
                    nd = 0.0
                    id_periode = 0.0

                tableau.append({
                    "Source": "Fin période",
                    "Dop": fin_intervalle - timedelta(days=1),
                    "Dv": fin_intervalle - timedelta(days=1),
                    "D": 0.0,
                    "C": 0.0,
                    "SD": abs(solde) if solde < 0 else 0.0,
                    "SC": solde if solde > 0 else 0.0,
                    "NjC": njc,
                    "NjD": njd,
                    "TxD": taux,
                    "ND": nd,
                    "ID": id_periode,
                    "CPFD": 0.0,
                    "CD": 0.0
                })

            # Début d'une nouvelle période de taux
            if jour <= date_fin:
                taux_nouveau = trouver_taux(jour)

                tableau.append({
                    "Source": "Début période",
                    "Dop": jour,
                    "Dv": jour,
                    "D": 0.0,
                    "C": 0.0,
                    "SD": abs(solde) if solde < 0 else 0.0,
                    "SC": solde if solde > 0 else 0.0,
                    "NjC": 0,
                    "NjD": 0,
                    "TxD": taux_nouveau,
                    "ND": 0.0,
                    "ID": 0.0,
                    "CPFD": 0.0,
                    "CD": 0.0
                })

            # Application des opérations du jour
            for m in evenements.get(jour, []):

                solde += m["Montant signé"]

                plus_fort_decouvert = max(
                    plus_fort_decouvert,
                    max(0.0, -solde)
                )

                tableau.append({
                    "Source": m["Source"],
                    "Dop": m["Dop"],
                    "Dv": m["Dv"],
                    "D": m["Débit"],
                    "C": m["Crédit"],
                    "SD": abs(solde) if solde < 0 else 0.0,
                    "SC": solde if solde > 0 else 0.0,
                    "NjC": 0,
                    "NjD": 0,
                    "TxD": taux_nouveau,
                    "ND": 0.0,
                    "ID": 0.0,
                    "CPFD": 0.0,
                    "CD": 0.0
                })

            curseur = jour

        # -------------------------------------------------
        # COMMISSIONS ET TOTAL
        # -------------------------------------------------

        commission_cpfd = plus_fort_decouvert * taux_cpfd / 100
        commission_cd = total_debits * taux_cd / 100

        # Affichage des commissions dans le tableau final
        tableau.append({
            "Source": "Capitalisation ID",
            "Dop": date_fin,
            "Dv": date_fin,
            "D": total_interets,
            "C": 0.0,
            "SD": total_interets,
            "SC": 0.0,
            "NjC": 0,
            "NjD": 0,
            "TxD": None,
            "ND": total_nombres,
            "ID": total_interets,
            "CPFD": 0.0,
            "CD": 0.0
        })

        tableau.append({
            "Source": "Capitalisation CPFD",
            "Dop": date_fin,
            "Dv": date_fin,
            "D": commission_cpfd,
            "C": 0.0,
            "SD": commission_cpfd,
            "SC": 0.0,
            "NjC": 0,
            "NjD": 0,
            "TxD": None,
            "ND": 0.0,
            "ID": 0.0,
            "CPFD": commission_cpfd,
            "CD": 0.0
        })

        tableau.append({
            "Source": "Capitalisation CD",
            "Dop": date_fin,
            "Dv": date_fin,
            "D": commission_cd,
            "C": 0.0,
            "SD": commission_cd,
            "SC": 0.0,
            "NjC": 0,
            "NjD": 0,
            "TxD": None,
            "ND": 0.0,
            "ID": 0.0,
            "CPFD": 0.0,
            "CD": commission_cd
        })

        total_agios = (
            total_interets + commission_cpfd + commission_cd
        )

        solde_final = solde - total_agios

        tableau.append({
            "Source": "Solde final",
            "Dop": date_fin,
            "Dv": date_fin,
            "D": 0.0,
            "C": 0.0,
            "SD": abs(solde_final) if solde_final < 0 else 0.0,
            "SC": solde_final if solde_final > 0 else 0.0,
            "NjC": 0,
            "NjD": 0,
            "TxD": None,
            "ND": 0.0,
            "ID": 0.0,
            "CPFD": 0.0,
            "CD": 0.0
        })

        # =================================================
        # 7. AFFICHAGE DU TABLEAU BANCAIRE
        # =================================================

        st.markdown("---")
        st.subheader("5. Tableau de compte courant")

        tableau_df = pd.DataFrame(tableau)

        ordre_colonnes = [
            "Source", "Dop", "Dv", "D", "C",
            "SD", "SC", "NjC", "NjD", "TxD",
            "ND", "ID", "CPFD", "CD"
        ]

        tableau_df = tableau_df[ordre_colonnes]

        st.dataframe(
            tableau_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Dop": st.column_config.DateColumn(
                    "Dop",
                    format="DD/MM"
                ),
                "Dv": st.column_config.DateColumn(
                    "Dv",
                    format="DD/MM"
                ),
                "D": st.column_config.NumberColumn(format="%.3f"),
                "C": st.column_config.NumberColumn(format="%.3f"),
                "SD": st.column_config.NumberColumn(format="%.3f"),
                "SC": st.column_config.NumberColumn(format="%.3f"),
                "NjC": st.column_config.NumberColumn(format="%d"),
                "NjD": st.column_config.NumberColumn(format="%d"),
                "TxD": st.column_config.NumberColumn(format="%.2f %%"),
                "ND": st.column_config.NumberColumn(format="%.3f"),
                "ID": st.column_config.NumberColumn(format="%.3f"),
                "CPFD": st.column_config.NumberColumn(format="%.3f"),
                "CD": st.column_config.NumberColumn(format="%.3f")
            }
        )

        # =================================================
        # 8. RÉCAPITULATIF
        # =================================================

        st.markdown("---")
        st.subheader("6. Résumé des résultats")

        recap = pd.DataFrame([
            ["Total des nombres débiteurs", total_nombres],
            ["Intérêts débiteurs (ID)", total_interets],
            ["Plus fort découvert", plus_fort_decouvert],
            ["Commission CPFD", commission_cpfd],
            ["Commission de débit (CD)", commission_cd],
            ["Total des agios", total_agios],
            ["Solde final après agios", solde_final]
        ], columns=["Désignation", "Montant"])

        st.dataframe(
            recap,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Montant": st.column_config.NumberColumn(
                    format="%.3f"
                )
            }
        )

        # =================================================
        # 9. COÛT RÉEL DU DÉCOUVERT
        # =================================================

        if total_nombres > 0:
            cout_reel = total_agios * 36500 / total_nombres
        else:
            cout_reel = 0.0

        st.success(
            f"Total des agios : {total_agios:,.3f} TND"
        )

        st.success(
            f"Coût réel du découvert : {cout_reel:,.3f} %"
        )

        # =================================================
        # 10. TÉLÉCHARGEMENT
        # =================================================

        csv = tableau_df.to_csv(
            index=False,
            sep=";",
            encoding="utf-8-sig"
        )

        st.download_button(
            "📥 Télécharger le tableau de compte",
            data=csv,
            file_name="tableau_compte_courant.csv",
            mime="text/csv",
            use_container_width=True
        )
