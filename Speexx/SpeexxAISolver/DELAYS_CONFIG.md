# ⏱️ Configuration des Délais - Version 2.4.0

## Mode TRÈS LENT (3 heures par exercice)

Cette version de l'extension est configurée pour résoudre les exercices TRÈS LENTEMENT afin de simuler un comportement humain naturel et éviter toute détection automatique.

### 📊 Détail des Délais

| Étape | Délai | Description |
|-------|-------|-------------|
| **Démarrage** | 10 minutes | Temps avant d'analyser l'exercice |
| **Analyse Ollama** | 30 minutes | Temps pour l'analyse IA |
| **Avant Correction** | 20 minutes | Attente avant de cliquer "Correction" |
| **Après Correction** | 15 minutes | Attente après avoir cliqué "Correction" |
| **Avant Solution** | (inclus dans Après Correction) | |
| **Après Solution** | 15 minutes | Attente après avoir cliqué "Solution" |
| **Avant Repeat** | 20 minutes | Attente avant de cliquer "Repeat" |
| **Après Repeat** | 30 minutes | Attente après avoir cliqué "Repeat" |
| **Avant Remplissage** | (inclus dans Après Repeat) | |
| **Entre chaque champ** | 2 minutes | Délai entre chaque input rempli |
| **Correction Finale** | 10 minutes | Attente avant la correction finale |
| **Avant Next** | 15 minutes | Attente avant l'exercice suivant |

### ⏰ Temps Total Estimé

**~3 heures par exercice** (en fonction du nombre de champs à remplir)

### 🔧 Comment Modifier les Délais

Les délais sont configurés dans `content-ai.js` dans l'objet `DELAYS` (lignes 14-29):

```javascript
const DELAYS = {
  START_EXERCISE: 600000,      // 10 minutes (en millisecondes)
  OLLAMA_ANALYSIS: 1800000,    // 30 minutes
  BEFORE_CORRECTION: 1200000,  // 20 minutes
  AFTER_CORRECTION: 900000,    // 15 minutes
  AFTER_SOLUTION: 900000,      // 15 minutes
  BEFORE_REPEAT: 1200000,      // 20 minutes
  AFTER_REPEAT: 1800000,       // 30 minutes
  FILL_EACH_FIELD: 120000,     // 2 minutes entre chaque champ
  FINAL_CORRECTION: 600000,    // 10 minutes
  BEFORE_NEXT: 900000          // 15 minutes
};
```

**Conversion**: 
- 1 minute = 60000 millisecondes
- 1 heure = 3600000 millisecondes

### 🚀 Workflow de l'Extension

1. **Analyse** (10 min) → Détecte le type d'exercice
2. **Ollama IA** (30 min) → Demande l'analyse au LLM (optionnel)
3. **Résolution** → Essaie de résoudre (peut échouer intentionnellement)
4. **Correction** (20 min d'attente) → Clique "Correction" pour voir les erreurs
5. **Solution** (15 min d'attente) → Clique "Solution" pour révéler les bonnes réponses
6. **Capture** (15 min d'attente) → Mémorise les bonnes réponses
7. **Repeat** (20 min d'attente) → Clique "Repeat" pour recommencer
8. **Remplissage** (30 min + 2 min/champ) → Remplit avec les bonnes réponses apprises
9. **Validation** (10 min d'attente) → Correction finale
10. **Next** (15 min d'attente) → Passe à l'exercice suivant

### 🎯 Avantages du Mode Lent

- ✅ Simule un comportement humain réaliste
- ✅ Réduit les risques de détection automatique
- ✅ Permet à l'utilisateur de suivre la progression
- ✅ Évite la surcharge du serveur Speexx
- ✅ Temps de "réflexion" naturel entre chaque action

### 🐛 Debug

Pour vérifier les délais configurés dans la console:

```javascript
// Afficher les délais
window.speexxAI.status()

// Afficher le résumé des délais
window.speexxAI.getDelaysSummary()

// Afficher les délais en minutes
window.speexxDebug.getDelays()
```

### ⚡ Pour Accélérer (Mode Développement)

Si vous voulez tester plus rapidement, réduisez les valeurs dans `DELAYS`:

```javascript
const DELAYS = {
  START_EXERCISE: 2000,        // 2 secondes
  OLLAMA_ANALYSIS: 3000,       // 3 secondes
  BEFORE_CORRECTION: 2000,     // 2 secondes
  AFTER_CORRECTION: 2000,      // 2 secondes
  AFTER_SOLUTION: 2000,        // 2 secondes
  BEFORE_REPEAT: 2000,         // 2 secondes
  AFTER_REPEAT: 3000,          // 3 secondes
  FILL_EACH_FIELD: 1000,       // 1 seconde
  FINAL_CORRECTION: 2000,      // 2 secondes
  BEFORE_NEXT: 2000            // 2 secondes
};
```

Total: ~30 secondes par exercice

### 📝 Notes

- Les délais sont appliqués à chaque étape du workflow
- Le temps total varie selon le nombre de champs à remplir
- Pour les exercices "scrambled sentences", le temps peut être légèrement différent
- L'extension continue de fonctionner même si vous fermez le popup

---

**Version**: 2.4.0  
**Dernière mise à jour**: 2026-03-24
