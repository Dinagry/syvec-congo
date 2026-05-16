# config.py
# ============================================================
# Configuration centrale SYVEC
# ============================================================
 
import os
from pathlib import Path
 
# Chemins du projet
BASE_DIR      = Path(__file__).parent
DATA_RAW      = BASE_DIR / 'data' / 'raw'
DATA_PROCESSED= BASE_DIR / 'data' / 'processed'
OUTPUT_ALERTES= BASE_DIR / 'output' / 'alertes'
OUTPUT_FIGURES= BASE_DIR / 'output' / 'figures'
 
# Paramètres épidémiologiques (calibrés sur données OMS Congo)
SEUIL_ALERTE_ZSCORE  = 2.0    # Standard OMS : z-score > 2 = alerte
SEUIL_ALERTE_ABSOLU  = {      # Seuils par maladie (cas pour 100k hab)
    'paludisme'   : 50.0,
    'cholera'     : 1.0,      # Zéro tolérance choléra
    'meningite'   : 5.0,
    'fievre_typhoide': 10.0,
}
SEMAINES_HISTORIQUE  = 52     # 1 an de données pour la baseline
 
# Populations régions Congo (CNSEE 2022)
POPULATIONS = {
    'Brazzaville' : 2388000,
    'Pointe-Noire': 1030000,
    'Bouenza'     : 358000,
    'Niari'       : 287000,
    'Cuvette'     : 198000,
    'Sangha'      : 95000,
    'Plateaux'    : 187000,
    'Pool'        : 241000,
    'Kouilou'     : 102000,
    'Lekoumou'    : 100000,
    'Likouala'    : 175000,
    'Cuvette-Ouest': 73000,
}
 
# Couleurs standardisées pour les graphiques
COULEURS_MALADIES = {
    'paludisme'       : '#0C447C',
    'cholera'         : '#791F1F',
    'meningite'       : '#3C3489',
    'fievre_typhoide' : '#633806',
}
