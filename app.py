import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Incidents Aéronautiques",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Dashboard de Gestion des Incidents Aéronautiques")

# Connexion à PostgreSQL
conn = st.connection("postgresql", type="sql")

# ====================== CHARGEMENT DES DONNÉES ======================
@st.cache_data(ttl=600)
def load_incidents():
    query = """
    SELECT 
        i.id_incident,
        i.date_occurrence,
        i.heure_occurrence,
        i.zone_occurrence,
        i.gravite,
        i.etat_dossier,
        i.description,
        a.immatriculation,
        a.type as type_aeronef,
        a.compagnie,
        c.description_cause,
        cen.nom_centre_ats,
        cen.fir,
        m.description_mesure,
        r.ref_reclamation,
        u.nom || ' ' || u.prenom as utilisateur
    FROM incident i
    LEFT JOIN aeronef a ON i.id_aeronef = a.id_aeronef
    LEFT JOIN causes c ON i.id_cause = c.id_cause
    LEFT JOIN centre_ats cen ON i.id_centre = cen.id_centre
    LEFT JOIN mesures_correctives m ON i.id_mesure = m.id_mesure
    LEFT JOIN reclamation r ON i.id_reclamation = r.id_reclamation
    LEFT JOIN utilisateur u ON i.id_utilisateur = u.id_utilisateur
    ORDER BY i.date_occurrence DESC NULLS LAST
    """
    df = conn.query(query, ttl=600)
    
    # Conversion sécurisée des types
    if not df.empty:
        df['date_occurrence'] = pd.to_datetime(
            df['date_occurrence'], errors='coerce'
        ).dt.date
        
        if 'heure_occurrence' in df.columns:
            df['heure_occurrence'] = pd.to_datetime(
                df['heure_occurrence'], errors='coerce'
            ).dt.time
        
        df = df.dropna(subset=['date_occurrence'])
    
    return df

df = load_incidents()

# ====================== SIDEBAR - FILTRES ======================
st.sidebar.header("🔎 Filtres")

if not df.empty and df['date_occurrence'].notna().any():
    min_date = df['date_occurrence'].min()
    max_date = df['date_occurrence'].max()
else:
    min_date = datetime.date(2020, 1, 1)
    max_date = datetime.date.today()

col1, col2 = st.sidebar.columns(2)
date_min = col1.date_input("Date minimum", value=min_date)
date_max = col2.date_input("Date maximum", value=max_date)

gravite_options = sorted(df['gravite'].dropna().unique()) if not df.empty else []
gravite_filter = st.sidebar.multiselect("Gravité", options=gravite_options, default=gravite_options)

compagnie_options = sorted(df['compagnie'].dropna().unique()) if not df.empty else []
compagnie_filter = st.sidebar.multiselect("Compagnie", options=compagnie_options, default=compagnie_options)

# ====================== APPLICATION DES FILTRES ======================
if df.empty:
    st.warning("Aucune donnée trouvée dans la table `incident`.")
    st.stop()

mask = (
    (df['date_occurrence'] >= date_min) &
    (df['date_occurrence'] <= date_max)
)

if gravite_filter:
    mask = mask & df['gravite'].isin(gravite_filter)

if compagnie_filter:
    mask = mask & (df['compagnie'].isin(compagnie_filter) | df['compagnie'].isna())

df_filtered = df[mask].copy()

# ====================== KPIs ======================
st.subheader("📊 Indicateurs Clés")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Incidents", len(df_filtered))
col2.metric(
    "Incidents Graves", 
    len(df_filtered[df_filtered['gravite'].str.contains("grave|high|élevé", case=False, na=False)])
)
col3.metric("Compagnies concernées", df_filtered['compagnie'].nunique())
col4.metric("Centres ATS", df_filtered['nom_centre_ats'].nunique())

# ====================== GRAPHIOUES ======================
st.subheader("📈 Visualisations")

col_g1, col_g2 = st.columns(2)

with col_g1:
    fig_comp = px.bar(
        df_filtered['compagnie'].value_counts().head(10),
        title="Top 10 des Compagnies",
        labels={'value': "Nombre d'incidents", 'index': 'Compagnie'}
    )
    st.plotly_chart(fig_comp, width="stretch", use_container_width=None)   # width="stretch"

with col_g2:
    if not df_filtered['description_cause'].dropna().empty:
        fig_cause = px.pie(
            df_filtered,
            names='description_cause',
            title="Répartition par Cause"
        )
        st.plotly_chart(fig_cause, width="stretch")
    else:
        st.info("Aucune cause renseignée")

# Graphique temporel
fig_time = px.histogram(
    df_filtered, 
    x='date_occurrence', 
    color='gravite',
    title="Évolution des incidents dans le temps",
    nbins=30
)
st.plotly_chart(fig_time, width="stretch")

# ====================== TABLEAU DES DONNÉES ======================
st.subheader(f"Liste des incidents filtrés ({len(df_filtered)})")

st.dataframe(
    df_filtered,
    width="stretch",           # ← Remplacé ici
    hide_index=True,
    column_config={
        "description": st.column_config.TextColumn("Description", width="large"),
        "date_occurrence": st.column_config.DateColumn("Date d'occurrence"),
        "heure_occurrence": st.column_config.TimeColumn("Heure"),
    }
)

# Détail d'un incident
if not df_filtered.empty:
    st.subheader("Détails d'un incident")
    incident_id = st.selectbox(
        "Sélectionner un incident", 
        options=df_filtered['id_incident'].tolist()
    )
    
    detail = df_filtered[df_filtered['id_incident'] == incident_id].iloc[0]
    st.json(detail.to_dict())

st.caption("Dashboard Incidents Aéronautiques - Connecté à PostgreSQL")