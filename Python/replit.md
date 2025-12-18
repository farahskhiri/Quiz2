# Quiz Interactif Python

## Overview
Application de quiz interactive en Python avec interface web moderne style Kahoot. Permet de tester ses connaissances avec des questions à choix multiples, un timer optionnel, et un système de score avec classement.

## Features
- Interface web moderne et responsive (HTML/CSS/JS)
- Questions à choix multiples (4 options)
- Timer optionnel (10, 15, 20 ou 30 secondes)
- Score en temps réel et pourcentage final
- Organisation par catégories (Sciences, Histoire, Géographie, Culture Générale, Informatique)
- Révision des erreurs après le quiz
- Classement des 10 meilleurs scores
- Ajout de questions personnalisées via l'interface
- Création de nouvelles catégories
- Données stockées en JSON
- API REST Flask

## Project Structure
```
├── app.py              # Backend Flask avec API REST
├── templates/
│   └── index.html      # Interface web (HTML/CSS/JS)
├── questions.json      # Base de données des questions
├── scores.json         # Classement des scores (créé automatiquement)
├── quiz.py             # Version terminal (legacy)
└── replit.md           # Documentation du projet
```

## API Endpoints
- `GET /` - Page principale
- `GET /api/categories` - Liste des catégories
- `GET /api/questions?category=X&limit=N` - Questions du quiz
- `POST /api/questions` - Ajouter une question personnalisée
- `DELETE /api/questions/<category>/<index>` - Supprimer une question
- `GET /api/leaderboard` - Classement des scores
- `POST /api/scores` - Enregistrer un score

## How to Run
L'application démarre automatiquement sur le port 5000.

## How to Add Questions
Utilisez le bouton "Ajouter des Questions" dans l'interface pour créer vos propres questions personnalisées. Vous pouvez choisir une catégorie existante ou en créer une nouvelle.

Format JSON pour ajout manuel dans `questions.json`:
```json
{
  "question": "Votre question ?",
  "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
  "answer": 0,
  "difficulty": "facile"
}
```
- `answer`: Index de la bonne réponse (0-3)
- `difficulty`: "facile", "moyen", ou "difficile"

## Categories Available
- Sciences
- Histoire
- Géographie
- Culture Générale
- Informatique
- + Catégories personnalisées
