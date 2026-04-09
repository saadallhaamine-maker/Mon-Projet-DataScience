# 📊 Projet Django Data Science - Prédicteur de Données

Ce projet a été réalisé dans le cadre de ma 2ème année d'études en **Data Science**. Il a obtenu la note de **20/20**.

## 📝 Description
L'application permet d'importer des jeux de données et d'utiliser un modèle de Machine Learning pré-entraîné (`.joblib`) pour générer des scores de fiabilité. L'interface est conçue pour être simple, moderne et responsive.

## 🛠️ Fonctionnalités
- **Chargement de modèle** : Intégration de modèles Scikit-learn via Joblib.
- **Visualisation** : Affichage dynamique des données sous forme de tableaux HTML.
- **Analyse** : Calcul automatique de la variance et des scores de précision.
- **Interface Pro** : Design basé sur Bootstrap 5.

## 🚀 Installation rapide
1. Cloner le dépôt : 
   `git clone https://github.com/TON_NOM/PROJET_DJANGO_DS.git`
2. Installer les requis : 
   `pip install -r requirements.txt`
3. Migrer la base de données : 
   `python manage.py migrate`
4. Lancer : 
   `python manage.py runserver`