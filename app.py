import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Suivi de Chantier", page_icon="🏗️", layout="wide")

st.title("🏗️ Centre de Supervision & Suivi de Chantier")
st.write("Bienvenue sur l'application de gestion opérationnelle du chantier.")

# 1. Chargement du fichier Excel
uploaded_file = st.sidebar.file_uploader(" Charger le fichier Excel du chantier", type=["xlsx"])

if uploaded_file is not None:
    # Lecture des onglets
    df_plan = pd.read_excel(uploaded_file, sheet_name="🏗 Planning général")
    df_week = pd.read_excel(uploaded_file, sheet_name="👷 Planning hebdomadaire")
    df_level = pd.read_excel(uploaded_file, sheet_name="🧱 Suivi par niveau")
    df_purch = pd.read_excel(uploaded_file, sheet_name="💰 Suivi des achats")
    df_qc = pd.read_excel(uploaded_file, sheet_name="📸 Réserves & QC")

    # Menu de navigation
    menu = st.sidebar.radio("Navigation", [
        "📊 Tableau de bord", 
        "🏗 Planning général", 
        "👷 Planning hebdomadaire", 
        "🧱 Suivi par niveau", 
        "💰 Suivi des achats", 
        "📸 Réserves & QC"
    ])

    # ----------------------------------------------------
    # 📊 TABLEAU DE BORD
    # ----------------------------------------------------
    if menu == "📊 Tableau de bord":
        st.header("📊 Vue d'ensemble et Indicateurs Clés")
        
        # Calcul des KPI
        total_tasks = len(df_plan)
        done_tasks = len(df_plan[df_plan["Statut"].str.contains("Terminé", na=False)])
        in_progress = len(df_plan[df_plan["Statut"].str.contains("En cours", na=False)])
        blocked = len(df_plan[df_plan["Statut"].str.contains("Bloqué", na=False)])
        total_spent = df_purch["Montant Total (FCFA)"].sum() if "Montant Total (FCFA)" in df_purch.columns else 0
        
        # Affichage des cartes KPI
        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Tâches Total", total_tasks)
        col2.metric("✅ Terminées", done_tasks)
        col3.metric("🟡 En cours", in_progress)
        col4.metric("🔴 Bloquées", blocked)
        col5.metric("💰 Total Dépensé", f"{total_spent:,.0f} FCFA")

        st.markdown("---")
        
        # Graphiques
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🏢 Progression Moyenne par Zone")
            if "% Avancement" in df_plan.columns:
                fig_zone = px.bar(
                    df_plan.groupby("Zone")["% Avancement"].mean().reset_index(),
                    x="Zone", y="% Avancement",
                    color="% Avancement",
                    color_continuous_scale="Viridis",
                    title="Avancement Moyen par Étage / Zone"
                )
                st.plotly_chart(fig_zone, use_container_width=True)

        with c2:
            st.subheader("👷 Tâches par Responsable")
            fig_resp = px.histogram(
                df_plan, x="Responsable", color="Statut",
                title="Charge de Travail et Statut par Intervenant"
            )
            st.plotly_chart(fig_resp, use_container_width=True)

    # ----------------------------------------------------
    # 🏗 PLANNING GÉNÉRAL
    # ----------------------------------------------------
    elif menu == "🏗 Planning général":
        st.header("🏗 Planning Général des Travaux")
        zone_filter = st.multiselect("Filtrer par Zone / Étage :", options=df_plan["Zone"].unique(), default=df_plan["Zone"].unique())
        filtered_df = df_plan[df_plan["Zone"].isin(zone_filter)]
        st.dataframe(filtered_df, use_container_width=True)

    # ----------------------------------------------------
    # 👷 PLANNING HEBDOMADAIRE
    # ----------------------------------------------------
    elif menu == "👷 Planning hebdomadaire":
        st.header("👷 Objectifs et Planning Hebdomadaire (Réunion Lundi)")
        st.dataframe(df_week, use_container_width=True)

    # ----------------------------------------------------
    # 🧱 SUIVI PAR NIVEAU
    # ----------------------------------------------------
    elif menu == "🧱 Suivi par niveau":
        st.header("🧱 Checklist et Étapes par Niveau")
        st.dataframe(df_level, use_container_width=True)

    # ----------------------------------------------------
    # 💰 SUIVI DES ACHATS
    # ----------------------------------------------------
    elif menu == "💰 Suivi des achats":
        st.header("💰 Dépenses et Achats de Matériaux")
        st.dataframe(df_purch, use_container_width=True)

    # ----------------------------------------------------
    # 📸 RÉSERVES ET CONTRÔLE QUALITÉ
    # ----------------------------------------------------
    elif menu == "📸 Réserves & QC":
        st.header("📸 Suivi des Réserves et Contrôle Qualité")
        st.dataframe(df_qc, use_container_width=True)

else:
    st.info("👈 Veuillez importer votre fichier Excel (`Suivi_Chantier_Complet_6_Onglets.xlsx`) dans le menu à gauche pour afficher l'application.")

