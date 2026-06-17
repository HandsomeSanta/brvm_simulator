import pandas as pd
import numpy as np
import os 
import logging
import config
from datetime import datetime

os.makedirs(config.LOGS_DIR, exist_ok=True)

basicConfig = {
    "filename": config.LOG_FILE,
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "level": logging.INFO
}

logger = logging.getLogger(__name__)
logging.basicConfig(**basicConfig)
df = pd.read_csv(config.DB_PATH)

def calculer_simulation(action, montant, date_debut):
    if date_debut < config.DATE_DEBUT_MINIMUM:
        logger.warning(f"Date {date_debut} antérieure au début des données ({config.DATE_DEBUT_MINIMUM})")
        return {
    "valeur_brvm": None,
    "gain_fcfa": None,
    "gain_pourcentage": None,
    "valeur_banque": None,
    "valeur_cash": None,
    "lignes_graphique": None
}         # ← 4 valeurs

    lignes_disponibles = df[
        (df['action'] == action) & (df['date'] >= date_debut)
    ].sort_values('date')

    if lignes_disponibles.empty:
        logger.warning(f"Aucune donnée disponible pour {action} à partir de {date_debut}")
        return {
    "valeur_brvm": None,
    "gain_fcfa": None,
    "gain_pourcentage": None,
    "valeur_banque": None,
    "valeur_cash": None,
    "lignes_graphique": None
}      # ← 4 valeurs

    prix_debut = lignes_disponibles['prix_cloture'].values[0]

    df_action = df[df['action'] == action].sort_values('date')
    prix_aujourdhui = df_action['prix_cloture'].values[-1]

    nb_actions = montant / prix_debut
    valeur_actuelle = nb_actions * prix_aujourdhui
    gain_fcfa = valeur_actuelle - montant
    gain_pourcentage = (gain_fcfa / montant) * 100

    date_debut_obj = datetime.strptime(date_debut, "%Y-%m-%d")
    nb_jours = (datetime.now() - date_debut_obj).days
    nb_annees = nb_jours / 365.25
    valeur_banque = montant * (1 + config.TAUX_BANQUE_ANNUEL) ** nb_annees
    valeur_cash = montant * (1 - config.TAUX_INFLATION) ** nb_annees

    logger.info(f"Simulation calculée : {action}, {montant} XOF, depuis {date_debut}")

    return {
    "valeur_brvm": valeur_actuelle,
    "gain_fcfa": gain_fcfa,
    "gain_pourcentage": gain_pourcentage,
    "valeur_banque": valeur_banque,
    "valeur_cash": valeur_cash,
    "lignes_graphique": lignes_disponibles
}


if __name__ == "__main__":
    print(calculer_simulation("SONATEL", 500000, "2020-01-01"))

    
     