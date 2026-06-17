import streamlit as st
import config 
import plotly.express as px
from calcul import calculer_simulation


st.title("Et si j'avais investi à la BRVM ?")
st.write("Decouvrez ce que votre investissement vaudrait aujourd'hui !")

action_choisie = st.selectbox("Choisissez une action :", config.actions)

st.write(f"Vous avez choisi l'action : {action_choisie}")

montant_investi = st.number_input("Montant investi (en XOF) :", min_value= 0, value=500000, step=10000)
date_debut = st.date_input("Date d'investissement :", min_value=config.DATE_DEBUT_MINIMUM)
date_debut_str = date_debut.strftime("%Y-%m-%d")

st.write(f"action : {action_choisie}, montant : {montant_investi} XOF, date : {date_debut_str}")

resultat = calculer_simulation(action_choisie, montant_investi, date_debut_str)
if resultat["valeur_brvm"] is None:
    st.error("Désolé, aucune donnée disponible pour cette action à partir de cette date.")
else:
    valeur_actuelle_formatee = f"{resultat['valeur_brvm']:,.0f} XOF".replace(",", " ")
    gain_fcfa_formate = f"{resultat['gain_fcfa']:,.0f} XOF".replace(",", " ")
    gain_pourcentage_formate = f"{resultat['gain_pourcentage']:.1f} %"  
    valeur_banque_formatee = f"{resultat['valeur_banque']:,.0f} XOF".replace(",", " ")
    valeur_cash_formatee = f"{resultat['valeur_cash']:,.0f} XOF".replace(",", " ")

    st.write(f"Valeur actuelle de votre investissement : {valeur_actuelle_formatee}")
    st.write(f"Gain en FCFA : {gain_fcfa_formate} ({gain_pourcentage_formate})")
    st.write(f"Valeur dans la banque : {valeur_banque_formatee}")
    st.write(f"Valeur en cash : {valeur_cash_formatee}")


    fig = px.line(resultat['lignes_graphique'], x='date', y='prix_cloture', title=f"Évolution du prix de l'action {action_choisie}")

    st.plotly_chart(fig, use_container_width=True)