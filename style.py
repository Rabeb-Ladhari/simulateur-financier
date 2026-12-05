import streamlit as st
from pathlib import Path
import base64


def apply_home_background():

    image_path = Path(__file__).parent / "fond_accueil.webp"

    with open(image_path, "rb") as image:
        encoded = base64.b64encode(image.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url(
                "data:image/webp;base64,{encoded}"
            );
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        .block-container {{
            padding-top: 1rem !important;
            padding-bottom: 0.5rem !important;
            max-width: 1500px !important;
            width: 95% !important;
        }}

        div[data-testid="stVerticalBlock"] {{
            gap: 0.45rem !important;
        }}

        .home-container {{
            background: rgba(235, 245, 255, 0.78);
            padding: 35px;
            border-radius: 22px;
            text-align: center;
            backdrop-filter: blur(4px);
        }}

        .home-title {{
            color: #174A7E;
            font-size: 54px;
            font-weight: bold;
        }}

        .home-subtitle {{
            color: #315F88;
            font-size: 40px;
        }}

        div.stButton > button {{
            width: 100%;
            min-height: 65px !important;
            height: 65px !important;
            border-radius: 15px;
            background: rgba(245, 250, 255, 0.94);
            color: #174A7E;
            border: 1px solid #A7C7E3;
            font-size: 25px;
            font-weight: bold;
        }}

        div.stButton > button:hover {{
            background: #D5E9FA;
            color: #123D68;
            border-color: #477EAD;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


def apply_calculation_background():

    st.markdown(
        """
        <style>

        /* ARRIERE-PLAN GENERAL */

        .stApp {
            background: linear-gradient(
                135deg,
                #EAF4FC,
                #C8DFF1,
                #A8C9E5
            );
            background-attachment: fixed;
        }

        .stApp,
        .stApp label,
        .stApp p,
        .stApp h1,
        .stApp h2,
        .stApp h3,
        .stApp span,
        .stApp div {
            color: #17324D;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        /* PAGE PLUS COMPACTE */

        .block-container {
            padding-top: 0.8rem !important;
            padding-bottom: 0.5rem !important;
            max-width: 1800px !important;
            width: 98% !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
        }

        div[data-testid="stVerticalBlock"] {
            gap: 0.45rem !important;
        }

        h1 {
            margin-top: 0.2rem !important;
            margin-bottom: 0.3rem !important;
        }

        h2, h3 {
            margin-top: 0.3rem !important;
            margin-bottom: 0.3rem !important;
        }

        .stApp p {
            margin-bottom: 0.3rem !important;
        }

        /* FORMULAIRES */

        div[data-testid="stForm"] {
            width: 100% !important;
            max-width: none !important;
            box-sizing: border-box;
            background: rgba(255,255,255,0.65) !important;
            padding: 30px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.8);
        }

        /* CHAMPS DE SAISIE */

        div[data-testid="stNumberInput"],
        div[data-testid="stDateInput"],
        div[data-testid="stTextInput"],
        div[data-testid="stSelectbox"],
        div[data-testid="stTextArea"] {
            width: 100% !important;
            max-width: none !important;
            box-sizing: border-box !important;
        }

        div[data-testid="stNumberInput"] input,
        div[data-testid="stTextInput"] input,
        div[data-testid="stTextArea"] textarea,
        div[data-baseweb="input"] input {
            background: #F7FBFF !important;
            background-color: #F7FBFF !important;
            color: #4169E1 !important;
            -webkit-text-fill-color: #4169E1 !important;
            caret-color: #4169E1 !important;
            font-size: 18px !important;
            min-height: 48px !important;
            border-color: #A8C8E0 !important;
            opacity: 1 !important;
        }

        div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
            background: #F7FBFF !important;
            color: #4169E1 !important;
            border-color: #A8C8E0 !important;
        }

        div[data-baseweb="select"] * {
            color: #4169E1 !important;
        }

        input::placeholder,
        textarea::placeholder {
            color: #7899D8 !important;
            -webkit-text-fill-color: #7899D8 !important;
            opacity: 1 !important;
        }

        div[data-testid="stDateInput"] {
            color-scheme: light !important;
            background: transparent !important;
        }

        div[data-testid="stDateInput"] [data-baseweb="input"],
        div[data-testid="stDateInput"] [data-baseweb="base-input"],
        div[data-testid="stDateInput"] [data-baseweb="input"] > div,
        div[data-testid="stDateInput"] [data-baseweb="base-input"] > div,
        div[data-testid="stDateInput"] [data-baseweb="input"] > div > div {
            background: #F7FBFF !important;
            background-color: #F7FBFF !important;
            background-image: none !important;
            border-color: #A8C8E0 !important;
        }

        div[data-testid="stDateInput"] [data-baseweb="input"] div,
        div[data-testid="stDateInput"] [data-baseweb="base-input"] div {
            background-color: #F7FBFF !important;
        }

        div[data-testid="stDateInput"] input,
        div[data-testid="stDateInput"] input[type="text"],
        div[data-testid="stDateInput"] input:focus,
        div[data-testid="stDateInput"] input:hover {
            appearance: none !important;
            background: #F7FBFF !important;
            background-color: #F7FBFF !important;
            color: #F7FBFF !important;
            -webkit-text-fill-color: #F7FBFF !important;
            caret-color: #4169E1 !important;
            opacity: 1 !important;
            font-size: 18px !important;
        }

        div[data-testid="stDateInput"] svg {
            color: #4169E1 !important;
            fill: #F7FBFF !important;
        }

        /* BOUTONS PLUS ET MOINS */

        div[data-testid="stNumberInput"] button {
            background: #E3F1FC !important;
            color: #174A7E !important;
            border: 1px solid #A8C8E0 !important;
        }

        div[data-testid="stNumberInput"] button svg {
            fill: #174A7E !important;
            color: #174A7E !important;
            stroke: #174A7E !important;
        }

        div[data-testid="stNumberInput"] button:hover {
            background: #C8E1F5 !important;
        }

        /* NAVIGATION : CINQ BOUTONS PLUS LARGES */

        div[data-testid="stHorizontalBlock"] div.stButton > button {
            width: 100% !important;
            min-height: 58px !important;
            height: 58px !important;
            padding: 8px 5px !important;
            font-size: 17px !important;
            font-weight: 600 !important;
            border-radius: 13px !important;
            white-space: normal !important;
        }

        /* BOUTON CALCULER */

        div.stButton > button,
        div[data-testid="stFormSubmitButton"] > button {
            width: 100% !important;
            min-height: 50px !important;
            height: 50px !important;
            border-radius: 12px;
            background: #F2F8FD !important;
            color: #174A7E !important;
            border: 1px solid #9BBFDE !important;
            font-size: 20px;
            font-weight: bold;
            padding: 6px 15px !important;
        }

        div.stButton > button *,
        div[data-testid="stFormSubmitButton"] > button * {
            color: #174A7E !important;
            -webkit-text-fill-color: #174A7E !important;
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] > button:hover {
            background: #D5E9FA !important;
        }

        /* RESULTATS */

        div[data-testid="stMetric"] {
            background: #F2F8FD !important;
            padding: 12px !important;
            border-radius: 12px !important;
            border: 1px solid #9BBFDE !important;
        }

        div[data-testid="stMetric"] > div,
        div[data-testid="stMetric"] [data-testid="stMetricLabel"],
        div[data-testid="stMetric"] [data-testid="stMetricValue"],
        div[data-testid="stMetric"] label,
        div[data-testid="stMetric"] label *,
        div[data-testid="stMetric"] [data-testid="stMetricValue"] *,
        div[data-testid="stMetric"] [data-testid="stMetricDelta"] * {
            background: transparent !important;
            color: #174A7E !important;
            -webkit-text-fill-color: #174A7E !important;
        }

        /* CADRE DU RESULTAT */

        div[data-testid="stAlert"],
        div[data-testid="stAlert"] > div,
        div[data-testid="stAlert"] p,
        div[data-testid="stSuccess"],
        div[data-testid="stSuccess"] > div,
        div[data-testid="stSuccess"] p {
            background: #F2F8FD !important;
            color: #174A7E !important;
            -webkit-text-fill-color: #174A7E !important;
            border-color: #9BBFDE !important;
        }

        div[data-testid="stAlert"] *,
        div[data-testid="stSuccess"] * {
            color: #174A7E !important;
            -webkit-text-fill-color: #174A7E !important;
        }

        /* TITRES */

        h1, h2, h3 {
            color: #174A7E !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


def show_navigation(current_page):

    pages = [
        ("Accueil", "accueil.py"),
        ("Compte courant", "pages/1_Compte_Courant.py"),
        ("Compte d'épargne", "pages/2_Compte_Epargne.py"),
        ("Intérêts simples", "pages/3_Interets_Simples.py"),
        ("Intérêts composés", "pages/4_Interets_Composes.py")
    ]

    columns = st.columns(len(pages), gap="small")

    for column, (name, path) in zip(columns, pages):

        with column:

            if name == current_page:
                st.button(
                    name,
                    disabled=True,
                    key="current_" + name,
                    use_container_width=True
                )

            else:
                if st.button(
                    name,
                    key="nav_" + name,
                    use_container_width=True
                ):
                    st.switch_page(path)