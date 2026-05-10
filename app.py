import streamlit as st
import pandas as pd
import numpy as np
import pickle
import json

# ══════════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="CarPrice AI · DEMANOU KENFACK",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ══════════════════════════════════════════════════════════════════
#  GLOBAL CSS
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0b0c0f !important;
    font-family: 'DM Sans', sans-serif;
    color: #e2e8f0;
}
[data-testid="stAppViewContainer"] > .main {
    background: #0b0c0f !important;
    padding: 0 !important;
}
[data-testid="block-container"] {
    padding: 2rem 3rem !important;
    max-width: 1400px;
    margin: 0 auto;
}
#MainMenu, footer, header { visibility: hidden; }
h1, h2, h3 { font-family: 'Syne', sans-serif; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #0f1923 0%, #0b0c0f 50%, #0f1923 100%);
    border: 1px solid #1e2a38;
    border-radius: 20px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(251,191,36,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -80px; left: -40px;
    width: 250px; height: 250px;
    background: radial-gradient(circle, rgba(56,189,248,0.06) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-badge {
    display: inline-block;
    background: rgba(251,191,36,0.12);
    border: 1px solid rgba(251,191,36,0.3);
    color: #fbbf24;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.3rem 0.9rem;
    border-radius: 20px;
    margin-bottom: 1rem;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.1;
    margin: 0 0 0.6rem 0;
    background: linear-gradient(90deg, #f8fafc 0%, #94a3b8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-title span {
    background: linear-gradient(90deg, #fbbf24, #f59e0b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    color: #64748b;
    font-size: 0.95rem;
    font-weight: 300;
    margin: 0;
}
.hero-meta {
    margin-top: 1.5rem;
    display: flex;
    gap: 2rem;
    flex-wrap: wrap;
}
.hero-meta-item {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.82rem;
    color: #475569;
}
.hero-meta-dot {
    width: 6px; height: 6px;
    background: #fbbf24;
    border-radius: 50%;
    display: inline-block;
}

/* ── Stat Cards ── */
.stat-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.stat-card {
    background: #111318;
    border: 1px solid #1e2535;
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    text-align: center;
}
.stat-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: #fbbf24;
    line-height: 1;
}
.stat-label {
    font-size: 0.72rem;
    color: #475569;
    margin-top: 0.3rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Cards ── */
.card {
    background: #111318;
    border: 1px solid #1e2535;
    border-radius: 16px;
    padding: 1.6rem;
}
.card-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 1.2rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.card-title::before {
    content: '';
    display: inline-block;
    width: 3px; height: 14px;
    background: #fbbf24;
    border-radius: 2px;
}

/* ── Result ── */
.result-box {
    background: linear-gradient(135deg, #111318, #0f1923);
    border: 1px solid #fbbf24;
    border-radius: 18px;
    padding: 2.5rem 2rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.result-box::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #fbbf24, transparent);
}
.result-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 0.8rem;
}
.result-price {
    font-family: 'Syne', sans-serif;
    font-size: 4rem;
    font-weight: 800;
    color: #fbbf24;
    line-height: 1;
}
.result-unit {
    font-size: 1.3rem;
    color: #64748b;
    font-weight: 400;
}
.result-inr {
    margin-top: 0.6rem;
    font-size: 0.88rem;
    color: #38bdf8;
}
.result-bar {
    margin-top: 1.5rem;
    height: 3px;
    background: #1e2535;
    border-radius: 2px;
    overflow: hidden;
}
.result-bar-fill {
    height: 100%;
    width: 100%;
    background: linear-gradient(90deg, #fbbf24, #f59e0b);
    border-radius: 2px;
}

/* ── Empty State ── */
.empty-state {
    background: #0f1218;
    border: 1px dashed #1e2535;
    border-radius: 18px;
    padding: 3rem 2rem;
    text-align: center;
    color: #334155;
}
.empty-icon { font-size: 3.5rem; margin-bottom: 1rem; }
.empty-text { font-size: 0.9rem; line-height: 1.7; }

/* ── Recap ── */
.recap-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.55rem 0;
    border-bottom: 1px solid #1a2030;
    font-size: 0.85rem;
}
.recap-row:last-child { border-bottom: none; }
.recap-key { color: #475569; }
.recap-val { color: #e2e8f0; font-weight: 500; }

/* ── Metrics pills ── */
.metrics-row {
    display: flex;
    gap: 0.8rem;
    flex-wrap: wrap;
    margin-top: 0.5rem;
}
.metric-pill {
    background: #0f1218;
    border: 1px solid #1e2535;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    flex: 1;
    text-align: center;
    min-width: 90px;
}
.metric-pill-val {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #38bdf8;
}
.metric-pill-lbl {
    font-size: 0.68rem;
    color: #334155;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 0.15rem;
}
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #1e2535, transparent);
    margin: 1rem 0;
}

/* ── Streamlit widget overrides ── */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #0f1218 !important;
    border-color: #1e2535 !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
}
div[data-baseweb="select"] > div:hover,
div[data-baseweb="input"] > div:focus-within {
    border-color: #fbbf24 !important;
}
label[data-testid="stWidgetLabel"] p {
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.06em !important;
    color: #64748b !important;
    text-transform: uppercase !important;
}
.stButton > button {
    background: linear-gradient(135deg, #fbbf24, #f59e0b) !important;
    color: #0b0c0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.05em !important;
    border: none !important;
    border-radius: 12px !important;
    width: 100% !important;
    box-shadow: 0 4px 20px rgba(251,191,36,0.25) !important;
}
.stButton > button:hover {
    box-shadow: 0 8px 30px rgba(251,191,36,0.4) !important;
}
[data-testid="stExpander"] {
    background: #111318 !important;
    border: 1px solid #1e2535 !important;
    border-radius: 14px !important;
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
#  LOAD MODEL
# ══════════════════════════════════════════════════════════════════
@st.cache_resource
def load_model():
    with open("neighbors.pkl", "rb") as f:
        model = pickle.load(f)
    with open("scaler.pkl", "rb") as f:
        scaler = pickle.load(f)
    with open("encoders.json") as f:
        encoders = json.load(f)
    with open("feature_names.json") as f:
        features = json.load(f)
    return model, scaler, encoders, features

model, scaler, encoders, feature_names = load_model()

# ══════════════════════════════════════════════════════════════════
#  HERO
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
    <div class="hero-badge">🤖 Machine Learning · KNN Régression</div>
    <h1 class="hero-title">Car Price <span>Predictor</span></h1>
    <p class="hero-sub">Estimez le prix d'un véhicule en temps réel grâce à l'intelligence artificielle</p>
    <div class="hero-meta">
        <div class="hero-meta-item">
            <div class="hero-meta-dot"></div> DEMANOU KENFACK Royal
        </div>
        <div class="hero-meta-item">
            <div class="hero-meta-dot"></div> L3 MTQ — Session Normale 2026
        </div>
        <div class="hero-meta-item">
            <div class="hero-meta-dot"></div> Dataset : CarPriceDataset_Final
        </div>
        <div class="hero-meta-item">
            <div class="hero-meta-dot"></div> Modèle : K-Nearest Neighbors
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
#  STAT CARDS
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<div class="stat-row">
    <div class="stat-card">
        <div class="stat-value">150</div>
        <div class="stat-label">Voitures analysées</div>
    </div>
    <div class="stat-card">
        <div class="stat-value">10</div>
        <div class="stat-label">Features utilisées</div>
    </div>
    <div class="stat-card">
        <div class="stat-value">k = 10</div>
        <div class="stat-label">Voisins optimaux</div>
    </div>
    <div class="stat-card">
        <div class="stat-value">0.357</div>
        <div class="stat-label">R² Score</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
#  3 COLONNES — FORMULAIRE
# ══════════════════════════════════════════════════════════════════
col_left, col_mid, col_right = st.columns([1, 1, 1], gap="large")

with col_left:
    st.markdown('<div class="card"><div class="card-title">🚗 Identité du véhicule</div>', unsafe_allow_html=True)
    company  = st.selectbox("Marque",             encoders["Company"])
    car_type = st.selectbox("Type de carrosserie", encoders["Type"])
    year     = st.slider("Année de fabrication",  2005, 2024, 2018)
    buyers   = st.number_input("Nombre de propriétaires", min_value=1, max_value=10, value=1)
    st.markdown('</div>', unsafe_allow_html=True)

with col_mid:
    st.markdown('<div class="card"><div class="card-title">⚙️ Spécifications techniques</div>', unsafe_allow_html=True)
    fuel         = st.selectbox("Type de carburant", encoders["Fuel"])
    transmission = st.selectbox("Transmission",      encoders["Transmission"])
    engine       = st.number_input("Cylindrée (cc)",  min_value=0, max_value=7000,  value=1500, step=50)
    horsepower   = st.number_input("Puissance (kW)",   min_value=0, max_value=600,   value=80,   step=5)
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="card"><div class="card-title">📍 Données d\'usage</div>', unsafe_allow_html=True)
    mileage    = st.number_input("Consommation (km/L)", min_value=0.0, max_value=50.0,   value=18.0, step=0.5)
    kms_driven = st.number_input("Kilométrage (km)",    min_value=0,   max_value=500000, value=40000, step=1000)
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    predict_btn = st.button("🔮  Estimer le Prix")
    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
#  RÉSULTAT
# ══════════════════════════════════════════════════════════════════
st.markdown("<br>", unsafe_allow_html=True)
res_left, res_right = st.columns([1, 1.4], gap="large")

with res_left:
    if predict_btn:
        company_enc      = encoders["Company"].index(company)
        type_enc         = encoders["Type"].index(car_type)
        fuel_enc         = encoders["Fuel"].index(fuel)
        transmission_enc = encoders["Transmission"].index(transmission)

        input_data = pd.DataFrame([{
            "Company":         company_enc,
            "Type":            type_enc,
            "Fuel":            fuel_enc,
            "Transmission":    transmission_enc,
            "Engine":          engine,
            "Mileage":         mileage,
            "Kms_driven":      kms_driven,
            "Buyers":          buyers,
            "Horsepower (kw)": horsepower,
            "Year":            year,
        }])[feature_names]

        input_scaled = scaler.transform(input_data)
        price_lakhs  = model.predict(input_scaled)[0]
        price_inr    = price_lakhs * 100_000
        price_eur    = price_lakhs * 1100

        st.markdown(f"""
        <div class="result-box">
            <div class="result-label">Prix estimé par le modèle KNN</div>
            <div class="result-price">{price_lakhs:.2f}
                <span class="result-unit">Lakhs</span>
            </div>
            <div class="result-inr">≈ {price_inr:,.0f} ₹ &nbsp;·&nbsp; ≈ {price_eur:,.0f} €</div>
            <div class="result-bar"><div class="result-bar-fill"></div></div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-icon">🚘</div>
            <div class="empty-text">
                Renseignez les caractéristiques<br>du véhicule et cliquez sur<br>
                <strong style="color:#fbbf24;">Estimer le Prix</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)

with res_right:
    if predict_btn:
        st.markdown('<div class="card"><div class="card-title">📋 Récapitulatif du véhicule</div>', unsafe_allow_html=True)
        rows = [
            ("🏭 Marque",          company),
            ("🚙 Carrosserie",      car_type),
            ("⛽ Carburant",        fuel),
            ("⚙️ Transmission",     transmission),
            ("📅 Année",            str(year)),
            ("🔩 Cylindrée",        f"{engine} cc"),
            ("⚡ Puissance",         f"{horsepower} kW"),
            ("🛣️ Consommation",      f"{mileage} km/L"),
            ("📍 Kilométrage",       f"{kms_driven:,} km"),
            ("👥 Propriétaires",     str(buyers)),
        ]
        html = "".join(f"""
        <div class="recap-row">
            <span class="recap-key">{k}</span>
            <span class="recap-val">{v}</span>
        </div>""" for k, v in rows)
        st.markdown(html, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
#  FOOTER
# ══════════════════════════════════════════════════════════════════
st.markdown("<br>", unsafe_allow_html=True)
with st.expander("📊 Performances du modèle"):
    st.markdown("""
    <div class="metrics-row">
        <div class="metric-pill">
            <div class="metric-pill-val">KNN</div>
            <div class="metric-pill-lbl">Algorithme</div>
        </div>
        <div class="metric-pill">
            <div class="metric-pill-val">10</div>
            <div class="metric-pill-lbl">k voisins</div>
        </div>
        <div class="metric-pill">
            <div class="metric-pill-val">0.357</div>
            <div class="metric-pill-lbl">R² Score</div>
        </div>
        <div class="metric-pill">
            <div class="metric-pill-val">36.39</div>
            <div class="metric-pill-lbl">RMSE</div>
        </div>
        <div class="metric-pill">
            <div class="metric-pill-val">24.44</div>
            <div class="metric-pill-lbl">MAE</div>
        </div>
        <div class="metric-pill">
            <div class="metric-pill-val">1324</div>
            <div class="metric-pill-lbl">MSE</div>
        </div>
    </div>
    <p style="color:#334155; font-size:0.8rem; margin-top:1rem; line-height:1.7;">
    <strong style="color:#475569;">Pipeline :</strong>
    Nettoyage → Encodage LabelEncoder → Normalisation StandardScaler → KNeighborsRegressor(k=10)
    </p>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; margin-top:2rem; color:#1e2535; font-size:0.75rem; letter-spacing:0.1em;">
    DEMANOU KENFACK Royal &nbsp;·&nbsp; L3 MTQ &nbsp;·&nbsp; Saint Jean Ingénieur &nbsp;·&nbsp; 2026
</div>
""", unsafe_allow_html=True)
