import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import numpy as np

print("Création du dataset de test...")
# On crée des données fictives pour que ça marche immédiatement
data = pd.DataFrame({
    'alcohol': [10, 12, 11, 14, 13, 9, 10, 15],
    'ph': [3.1, 3.5, 3.2, 3.8, 3.1, 3.0, 3.2, 3.9],
    'quality': [0, 1, 0, 1, 1, 0, 0, 1]
})

X = data[['alcohol', 'ph']]
y = data['quality']

print("Entraînement de l'IA...")
model = RandomForestClassifier(n_estimators=10)
model.fit(X, y)

# Sauvegarde
joblib.dump(model, 'predictor/ml_model.joblib')
print("SUCCÈS : Le fichier ml_model.joblib a été créé !")