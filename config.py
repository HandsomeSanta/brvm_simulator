#config
import os 
#---CHEMINS---

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOGS_DIR = os.path.join(BASE_DIR, "logs")

LOG_FILE = os.path.join(LOGS_DIR, "app.log")


actions = [
    "SONATEL",    # Télécoms — très connue
    "ECOBANK",    # Banque — très connue
    "PALMCI",     # Agro-industrie
    "BICICI",     # Banque ivoirienne
    "SOGB",       # Caoutchouc
    "SITAB",      # Tabac
]

 # ----- PARAMETRES FINANCIERS ----- 
TAUX_BANQUE_ANNUEL = 0.093
TAUX_INFLATION = 0.02   
TAUX_CASH      = 0.0         

 # ----- PARAMETRES APP -----
DEVISE = "XOF"
DATE_DEBUT_MINIMUM = "2020-01-01"


DB_NAME = "brvm_prices.csv"
DB_PATH = os.path.join(DATA_DIR, DB_NAME)



