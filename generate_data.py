# generate_data.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import config

# --- PARAMÈTRES ---
np.random.seed(42)

PRIX_DEPART = {
    "SONATEL" : 15000,
    "ECOBANK" : 12,
    "PALMCI"  : 6500,
    "BICICI"  : 8000,
    "SOGB"    : 3500,
    "SITAB"   : 4200,
}

VOLATILITE = {
    "SONATEL" : 0.015,
    "ECOBANK" : 0.020,
    "PALMCI"  : 0.012,
    "BICICI"  : 0.010,
    "SOGB"    : 0.018,
    "SITAB"   : 0.014,
}

# --- ÉTAPE 1 : générer les jours ouvrés ---
def generer_jours_ouvres(date_debut, date_fin):
    dates   = []
    current = datetime.strptime(date_debut, "%Y-%m-%d")
    fin     = datetime.strptime(date_fin,   "%Y-%m-%d")

    while current <= fin:
        if current.weekday() < 5:
            dates.append(current.strftime("%Y-%m-%d"))
        current = current + timedelta(days=1)

    return dates

# --- ÉTAPE 2 : générer les prix d'une action ---
def generer_prix(prix_depart, volatilite, nb_jours):
    prix = [prix_depart]

    for _ in range(nb_jours - 1):
        variation    = np.random.normal(0, volatilite)
        nouveau_prix = prix[-1] * (1 + variation)
        prix.append(round(nouveau_prix, 2))

    return prix

# --- ÉTAPE 3 : construire le CSV ---
def generer_csv():
    dates    = generer_jours_ouvres(
        config.DATE_DEBUT_MINIMUM,
        "2025-12-31"
    )
    nb_jours = len(dates)
    lignes   = []

    for action in config.actions:
        prix = generer_prix(
            PRIX_DEPART[action],
            VOLATILITE[action],
            nb_jours
        )

        for i, date in enumerate(dates):
            lignes.append({
                "action"      : action,
                "date"        : date,
                "prix_cloture": prix[i]
            })

    df = pd.DataFrame(lignes)
    df.to_csv(config.DB_PATH, index=False)
    print(f"✅ {len(df)} lignes générées → {config.DB_PATH}")

# --- POINT D'ENTRÉE ---
if __name__ == "__main__":
    generer_csv()                        