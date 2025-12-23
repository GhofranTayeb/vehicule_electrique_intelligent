import streamlit as st
import pandas as pd
import os
import numpy as np
import plotly.graph_objects as go

from simulation_trajet import calcul_consommation
from gestion_batterie import Batterie
from optimisation_energie import calcul_regeneration, ajuster_couple

# ===============================
# CHEMINS ABSOLUS
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

PROFILS_PATH = os.path.join(DATA_DIR, "profils_conduite.xlsx")
BATTERIE_PATH = os.path.join(DATA_DIR, "donnees_batterie.xlsx")

# ===============================
# CONFIGURATION STREAMLIT
# ===============================
st.set_page_config(page_title="VE – Gestion Énergie", layout="centered")
st.title("🚗 Système Intelligent de Gestion d'Énergie")

# ===============================
# CHARGEMENT DES DONNÉES
# ===============================
@st.cache_data
def charger_donnees():
    profils = pd.read_excel(PROFILS_PATH)
    batterie = pd.read_excel(BATTERIE_PATH)
    return profils, batterie

profils_df, batterie_df = charger_donnees()

# ===============================
# AFFICHAGE DES DONNÉES
# ===============================
st.subheader("📋 Profils de conduite")
st.dataframe(profils_df)

st.subheader("🔋 Données batterie")
st.dataframe(batterie_df)

st.divider()

# ===============================
# ENTRÉES UTILISATEUR
# ===============================
st.subheader("⚙️ Paramètres du trajet")

distance = st.slider("Distance du trajet (km)", 5, 200, 50)

type_trajet = st.selectbox(
    "Type de trajet",
    ["urbain", "autoroute", "montagne"]
)

trafic = st.selectbox(
    "Niveau de trafic",
    ["fluide", "moyen", "dense"]
)

temperature = st.slider(
    "Température extérieure (°C)",
    -5, 40, 20
)

profil = st.selectbox(
    "Profil de conduite",
    profils_df["profil"].tolist()
)

st.divider()

# ===============================
# SIMULATION
# ===============================
st.subheader("🧠 Résultats de la simulation")

# Consommation énergétique
energie = calcul_consommation(
    distance,
    type_trajet,
    trafic,
    temperature
)

# Batterie
batterie = Batterie()
batterie.consommer(energie)

# Régénération
declivite = 8 if type_trajet == "montagne" else 2
regen = calcul_regeneration(
    declivite=declivite,
    vitesse=60,
    freinage=0.7
)

batterie.regenerer(regen)

# Couple moteur
facteur_couple = ajuster_couple(profil)

# Autonomie
consommation_moyenne = 0.18  # kWh/km moyen
autonomie = batterie.autonomie_restante(consommation_moyenne)

# ===============================
# AFFICHAGE DES INDICATEURS
# ===============================
col1, col2 = st.columns(2)

with col1:
    st.metric("⚡ Énergie consommée (kWh)", round(energie, 2))
    st.metric("🔄 Énergie régénérée (kWh)", round(regen, 2))

with col2:
    st.metric("🔋 Batterie restante (%)", round(batterie.soc * 100, 1))
    st.metric("📏 Autonomie estimée (km)", round(autonomie, 1))

st.metric("⚙️ Facteur de couple moteur", facteur_couple)

st.divider()

# ===============================
# COURBES DYNAMIQUES
# ===============================
st.subheader("📈 Évolution de l'énergie sur le trajet")

# Simulation de la consommation et régénération par km
kms = np.arange(1, distance + 1)
conso_km = np.array([calcul_consommation(1, type_trajet, trafic, temperature) for _ in kms])
regen_km = np.array([calcul_regeneration(declivite, 60, 0.7) * 0.1 for _ in kms])  # fraction par km

# Tracer avec Plotly
fig = go.Figure()
fig.add_trace(go.Scatter(x=kms, y=conso_km, mode='lines', name='Énergie consommée'))
fig.add_trace(go.Scatter(x=kms, y=regen_km, mode='lines', name='Énergie régénérée'))
fig.update_layout(
    title="Évolution de l'énergie sur le trajet",
    xaxis_title="Distance (km)",
    yaxis_title="Énergie (kWh)"
)
st.plotly_chart(fig)

# ===============================
# RECOMMANDATIONS
# ===============================
st.subheader("💡 Recommandations intelligentes")

if profil == "sport":
    st.warning("Conduite sportive détectée → Passez en mode ECO pour augmenter l'autonomie.")
elif profil == "eco":
    st.success("Conduite optimisée 👍 Bonne gestion de l'énergie.")
else:
    st.info("Conduite normale → L'autonomie peut être améliorée.")

if temperature < 5 or temperature > 30:
    st.warning("Température défavorable → Gestion thermique recommandée.")

st.success("Simulation terminée avec succès ✅")
