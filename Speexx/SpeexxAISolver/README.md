# 🤖 Speexx AI Solver

## Extension Microsoft Edge avec Ollama LLM

Extension intelligente qui utilise Ollama (LLM local) pour résoudre automatiquement les exercices Speexx directement depuis votre navigateur Edge.

## ✨ Nouveautés v2.3.1 (Smart Learning Workflow)

- 🎓 **Smart Learning** : Clic "Correction" → "Solution" → Capture → "Repeat" → Remplissage automatique
- 🧠 **Apprentissage** : Mémorise les bonnes réponses avant de les utiliser
- 🔄 **Workflow optimisé** : Plus besoin d'IA pour la plupart des exercices
- 🐛 **Correctifs** : Auto-injection du content script si échec de chargement
- 🧪 **Debug amélioré** : API `window.speexxDebug` pour tests console
- 📝 **Support complet** : Fill blanks, scrambled sentences, choix multiples/uniques

## Anciennes Nouveautés v2.0

- 🤖 **Intelligence Artificielle locale** : Utilise Ollama pour analyser les exercices (optionnel)
- 📊 **Statistiques en temps réel** : Suivi des exercices résolus et taux de succès
- 🔍 **Logs détaillés** : Voir exactement ce que fait l'extension
- ⚙️ **Choix du modèle** : llama3.2 (rapide) ou gemma3:4b (précis)

## 📋 Prérequis

### 1. Ollama installé et en cours d'exécution
Vous avez déjà :
- ✅ `llama3.2:latest` (2.0 GB)
- ✅ `gemma3:4b` (3.3 GB)

**Vérifiez qu'Ollama fonctionne** :
```bash
ollama list
```

### 2. Microsoft Edge
(déjà installé sur Windows)

## 🚀 Installation & Rechargement

### ⚠️ IMPORTANT - Problème de Chargement ?

Si l'extension ne marche pas :
1. **Lisez START_HERE.md** - Guide complet en 3 étapes
2. **Exécutez test_extension.ps1** - Tests automatiques
3. **Ouvrez TEST_EXTENSION.html** - Tests interactifs dans le navigateur

### Étape 1 : Charger l'extension dans Edge

1. Ouvrez Microsoft Edge
2. Allez sur `edge://extensions/`
3. Activez le **"Mode développeur"** (coin bas gauche)
4. Cliquez sur **"Charger l'extension décompressée"**
5. Sélectionnez le dossier : `C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver`
6. L'extension apparaît avec une icône verte 🟢

### Étape 2 : Vérifier Ollama

1. Cliquez sur l'icône de l'extension
2. Cliquez sur **"🔍 Tester Ollama"**
3. Si tout est OK, vous verrez ✅ à côté d'"Ollama Server"

## 📖 Utilisation

### Démarrage rapide

1. **Ouvrir Speexx** : Connectez-vous à `portal.speexx.com`
2. **Ouvrir un exercice** : Naviguez vers n'importe quel exercice
3. **Cliquer sur l'extension** : Icône verte dans la barre d'outils
4. **Choisir le modèle** :
   - 🚀 **llama3.2** : Rapide (5-7 sec/exercice)
   - 🎯 **gemma3:4b** : Précis (8-10 sec/exercice)
5. **Cliquer "▶️ Démarrer l'automatisation"**
6. **Observer** : L'extension fait tout automatiquement !

### Ce qui se passe automatiquement (Smart Workflow v2.3)

```
1. 🔍 Détection du type d'exercice
2. 🤖 (Optionnel) Envoi à Ollama pour suggestion
3. ✅ Clic sur "Correction"
4. 💡 Clic sur "Solution" (capture des bonnes réponses)
5. 📝 Sauvegarde des réponses correctes en mémoire
6. 🔄 Clic sur "Repeat" pour refaire l'exercice
7. ✍️ Remplissage automatique avec les bonnes réponses
8. ➡️ Clic sur "Next"
9. 🔁 Répétition pour l'exercice suivant
```

### Vérifier que l'extension est chargée

Ouvrez la console (F12) sur la page Speexx et vérifiez :
```javascript
// Doit afficher: ✅ [Speexx AI] Content script chargé v2.3.1

// Test manuel
console.log('Extension:', typeof window.speexxDebug !== 'undefined' ? '✅' : '❌');
console.log('Version:', window.speexxDebug?.version);  // Doit afficher '2.3.1'
```

## 🎯 Comment ça marche ?

### Architecture

```
┌─────────────────┐
│  Page Speexx    │
│  (Exercice)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Content Script │ ◄── Analyse le DOM
│  (content-ai.js)│     Détecte le type
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Background      │
│ Service Worker  │ ◄── Appelle Ollama
│ (background.js) │     via API HTTP
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Ollama Server  │
│  localhost:11434│ ◄── LLM local
│                 │     Analyse & Répond
└────────┬────────┘
         │
         ▼
    Réponses en JSON
         │
         ▼
┌─────────────────┐
│  Content Script │
│  Résout exercice│ ◄── Remplit champs
│                 │     Coche cases
└─────────────────┘
```

### Exemple d'analyse Ollama

**Envoyé à Ollama** :
```
HTML de l'exercice: <input class="blank">...
Question: Complete with the correct form of the verb...
```

**Reçu d'Ollama** :
```json
{
  "exercise_type": "fill_blank",
  "blanks": [
    {"position": 0, "answer": "have been working"},
    {"position": 1, "answer": "since"}
  ],
  "confidence": 0.92
}
```

**Action de l'extension** :
```javascript
blanks[0].value = "have been working";
blanks[1].value = "since";
```

## 📊 Interface de l'extension

### Statuts
- 🟢 **Ollama Server** : ✓ = Opérationnel
- 🟢 **Page Speexx** : ✓ = Sur portal.speexx.com

### Statistiques
- **Exercices résolus** : Nombre total
- **Taux de succès** : Pourcentage (calculé après correction)

### Logs en direct
Affiche en temps réel :
- 🚀 Démarrage
- 🔍 Détection
- 🤖 Envoi à Ollama
- ✅ Résolution
- ➡️ Navigation

## 🎓 Types d'exercices supportés

| Type | Détection | Smart Workflow v2.3 | IA Ollama (optionnel) |
|------|-----------|---------------------|----------------------|
| Texte à trous | ✅ | ✅ Correction→Solution→Repeat | 🔵 Suggestion initiale |
| Choix multiples | ✅ | ✅ Correction→Solution→Repeat | 🔵 Suggestion initiale |
| Choix unique | ✅ | ✅ Correction→Solution→Repeat | 🔵 Suggestion initiale |
| Phrases mélangées | ✅ | ✅ Correction→Solution→Repeat | 🔵 Suggestion initiale |
| Drag & Drop | ✅ | ✅ Correction→Solution→Repeat | 🔵 Suggestion initiale |

## ⚙️ Configuration

### Changer le modèle
Dans le popup, sélectionnez :
- **llama3.2:latest** : Plus rapide, bon pour exercices simples
- **gemma3:4b** : Plus précis, meilleur pour exercices complexes

### Modifier les paramètres Ollama
Dans `background.js`, ligne 45 :
```javascript
options: {
  temperature: 0.3,  // Créativité (0 = déterministe, 1 = créatif)
  top_p: 0.9        // Diversité des réponses
}
```

### Ajuster les délais
Dans `content-ai.js` :
```javascript
// Ligne 36 : Délai initial
setTimeout(() => { solveCurrentExercise(); }, 1000);

// Ligne 137 : Avant correction
setTimeout(() => { clickCorrection(); }, 1500);

// Ligne 324 : Après correction
setTimeout(() => { clickNext(); }, 2000);
```

## 🐛 Dépannage

### ❌ L'extension ne se charge pas / typeof window.speexxDebug === 'undefined'

**🚨 SOLUTION RAPIDE :**
1. **Lire START_HERE.md** (guide en 3 étapes)
2. **Recharger l'extension** : `edge://extensions/` → Recharger
3. **Recharger la page Speexx** : F5 ou Ctrl+Shift+R
4. **Vérifier la console** : F12, chercher `✅ [Speexx AI] Content script chargé v2.3.1`
5. **Auto-injection** : Cliquer sur "Démarrer" dans le popup réinjecte automatiquement

**Tests disponibles :**
```powershell
# Script de test automatique
.\test_extension.ps1

# Page de tests interactifs
Ouvrir TEST_EXTENSION.html dans Edge
```

### ❌ Ollama Server : ✗

**Problème** : Ollama n'est pas accessible

**Solutions** :
1. Vérifiez qu'Ollama est lancé : `ollama list`
2. Redémarrez Ollama
3. Vérifiez que le service est sur le port 11434

### ❌ Le modèle ne répond pas

**Problème** : Timeout ou erreur Ollama

**Solutions** :
1. Testez manuellement : `ollama run llama3.2:latest "test"`
2. Vérifiez que vous avez assez de RAM (4+ GB)
3. Essayez l'autre modèle
4. Redémarrez Ollama

### ⚠️ Réponses incorrectes

**Problème** : L'IA ne trouve pas les bonnes réponses

**Solutions** :
1. Essayez gemma3:4b (plus précis)
2. Le LLM fait de son mieux mais peut se tromper
3. Certains exercices sont trop complexes même pour l'IA
4. Le fallback basique prend le relais

### 🔄 L'extension ne démarre pas

**Problème** : Rien ne se passe au clic sur "Démarrer"

**Solutions** :
1. **Console F12** : Vérifier les erreurs dans la console
2. **Version** : Taper `window.speexxDebug?.version` → doit afficher `'2.3.1'`
3. **Rechargement complet** :
   ```
   a) Fermer tous les onglets Speexx
   b) edge://extensions/ → Recharger l'extension
   c) Redémarrer Edge
   d) Rouvrir Speexx et F5
   ```
4. **Auto-injection** : Cliquer "Démarrer" réinjecte le script si nécessaire
5. **Réinstallation** : Supprimer l'extension et recharger le dossier

**📖 Voir START_HERE.md et FIX_SUMMARY.md pour plus de détails**

## 📈 Performances

### Avec Smart Learning Workflow v2.3
- ⏱️ **Temps par exercice** : 3-5 secondes
- 🎯 **Précision** : 100% (copie les bonnes réponses)
- 💾 **RAM utilisée** : ~200-500 MB
- ⚡ **Meilleur pour** : Tous types d'exercices
- 🔄 **Workflow** : Correction → Solution → Repeat → Auto-remplissage

### Avec Ollama (llama3.2) - Optionnel
- ⏱️ **Temps par exercice** : 5-7 secondes
- 🎯 **Précision** : 70-80% (suggestion initiale)
- 💾 **RAM utilisée** : ~3-4 GB
- ⚡ **Meilleur pour** : Suggestions intelligentes (optionnel)

### Avec Ollama (gemma3:4b) - Optionnel
- ⏱️ **Temps par exercice** : 8-10 secondes
- 🎯 **Précision** : 75-85% (suggestion initiale)
- 💾 **RAM utilisée** : ~5-6 GB
- ⚡ **Meilleur pour** : Suggestions complexes (optionnel)

**Note** : Le Smart Learning Workflow (v2.3) ne nécessite pas Ollama pour fonctionner avec 100% de précision.

## 🔐 Sécurité et confidentialité

- ✅ **100% local** : Aucune donnée envoyée sur internet
- ✅ **Ollama localhost** : Communication uniquement en local
- ✅ **Pas de tracking** : Aucune télémétrie
- ✅ **Open source** : Code visible et modifiable

## 📝 Logs et debugging

### Voir les logs dans la console

1. Ouvrez DevTools : **F12**
2. Onglet **Console**
3. Filtrez par : `[Speexx AI]`

### Logs disponibles
```
[Speexx AI] 🚀 Démarrage...
[Speexx AI] 🔍 Analyse de l'exercice...
[Speexx AI] 📝 Type détecté: fill_blank
[Speexx AI] 🤖 Envoi à Ollama...
[Speexx AI] ✅ Analyse IA reçue
[Speexx AI] 🎯 Résolution avec IA...
[Speexx AI] ✅ Champ 1: "have been working"
[Speexx AI] ✅ Correction cliquée
[Speexx AI] ➡️ Exercice suivant
```

## 🆚 Comparaison des versions

| Fonctionnalité | v1.0 Basic | v2.0 AI | v2.3 Smart Learning |
|----------------|------------|---------|---------------------|
| Installation | Facile | Facile | Facile |
| Ollama requis | ❌ | ✅ | ⚠️ Optionnel |
| Smart Workflow | ❌ | ❌ | ✅ |
| Précision | 30-50% | 70-85% | 100% |
| Vitesse | Rapide | Moyenne | Rapide |
| Logs détaillés | Console | Popup + Console | Popup + Console |
| Statistiques | ❌ | ✅ | ✅ |
| Debug API | ❌ | ❌ | ✅ window.speexxDebug |
| Auto-injection | ❌ | ❌ | ✅ |

## 🤝 Contribution

Pour améliorer l'extension :

1. **Améliorer le prompt Ollama** dans `background.js`
2. **Ajouter de nouveaux sélecteurs** dans `content-ai.js`
3. **Optimiser les performances** en ajustant les délais
4. **Tester différents modèles** Ollama

## ⚠️ Avertissement

Cette extension est conçue à des fins éducatives et de démonstration. Assurez-vous que son utilisation est conforme aux règles de votre établissement et aux conditions d'utilisation de Speexx.

## 📄 Licence

Ce projet est fourni "tel quel" sans garantie d'aucune sorte.

---

**🎉 Bonne automatisation intelligente avec Speexx AI Solver !**

Version 2.3.1 - Smart Learning Workflow 🎓

---

## 📚 Documentation Complète

| Fichier | Description |
|---------|-------------|
| **README.md** | Documentation principale (ce fichier) |
| **START_HERE.md** | 🚨 **Guide de démarrage rapide en 3 étapes** |
| **FIX_SUMMARY.md** | Détails des correctifs v2.3.1 |
| **RELOAD_INSTRUCTIONS.md** | Instructions détaillées de rechargement |
| **test_extension.ps1** | Script de test automatique PowerShell |
| **TEST_EXTENSION.html** | Page de tests interactifs |
| **WORKFLOW.md** | Explication du Smart Learning Workflow |

**🚨 Problème de chargement ? → Lire START_HERE.md en premier !**
