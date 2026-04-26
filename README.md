# 🎓 Système de Recommandation Hybride pour Moodle

Ce projet présente un système de recommandation de cours intelligent, conçu pour être intégré à une plateforme d'apprentissage comme Moodle. Il utilise une approche hybride combinant le filtrage collaboratif et le filtrage basé sur le contenu.

## 📝 1. Analyse du contexte (Partie 1)
Moodle est une plateforme e-learning open-source. L'intégration d'un système de recommandation permet de :
- **Personnaliser le parcours** : Suggérer des ressources selon le profil de l'apprenant.
- **Exploiter les données** : Utiliser les logs d'activité (clics) et les notes pour prédire les besoins futurs.

## 🏗️ 2. Architecture du Système (Partie 2)
Le système suit une architecture en 3 couches (3-Tiers) :
1. **Couche Données** : Dataset Coursera nettoyé et modèles sérialisés (.pkl).
2. **Couche Logique** : API REST construite avec **FastAPI** gérant le moteur hybride.
3. **Couche Présentation** : Interface utilisateur moderne (HTML/JS) intégrable à Moodle.

<img width="768" height="650" alt="Capture d&#39;écran 2026-04-27 000243" src="https://github.com/user-attachments/assets/5b25899c-9ff2-4f68-ae71-a664773cbc9e" />


## 🤖 3. Algorithmes et Démarche DevOps (Partie 3)
### Algorithmes
- **SVD (Singular Value Decomposition)** : Via la bibliothèque `Surprise`, pour prédire les notes personnalisées (Collaboratif).
- **TF-IDF & Similarité Cosinus** : Pour trouver des cours sémantiquement proches (Content-Based).
- **Logique Hybride** : Le système filtre par sujet puis classe par score de prédiction utilisateur.

### Démarche DevOps
- **Industrialisation** : Utilisation de FastAPI pour transformer le modèle en service web.
- **Conteneurisation** : Un `Dockerfile` est fourni pour garantir le déploiement sur n'importe quel environnement.
- **Organisation** : Structure modulaire séparant le Backend et le Frontend.

## 🚀 4. Suivi et Évolution (Partie 4)
- **Ré-entraînement** : Le modèle peut être mis à jour régulièrement avec les nouvelles données de Moodle.
- **Qualité** : Utilisation de mesures de performance (RMSE/MAE) lors de l'entraînement pour valider la précision des recommandations.

## 📦 5. Installation
1. Installer les dépendances : `pip install -r requirements.txt`
2. Lancer l'API : `uvicorn app:app --reload`
3. Ouvrir `index.html` dans un navigateur.
