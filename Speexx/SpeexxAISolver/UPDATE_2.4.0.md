# 🔄 Mise à Jour vers v2.4.0 - Mode Lent (3h/exercice)

## ✅ Changements dans cette version

### Nouveautés
- ⏱️ **Mode TRÈS LENT**: ~3 heures par exercice
- 📊 Délais configurables pour chaque étape
- 🧠 Remplissage progressif des champs (2 min entre chaque)
- 🎯 Simulation de comportement humain naturel
- 📝 Documentation complète des délais

### Délais Principaux
- 🚀 Démarrage: 10 minutes
- 🤖 Analyse Ollama: 30 minutes  
- ⏸️ Entre chaque action: 15-20 minutes
- ✍️ Entre chaque champ: 2 minutes
- ⏭️ Avant exercice suivant: 15 minutes

**Temps total estimé: ~3 heures par exercice**

## 🔧 Comment Recharger l'Extension

### Méthode 1: Via Edge (Recommandée)

1. **Ouvrir Edge Extensions**
   - Tapez `edge://extensions/` dans la barre d'adresse
   - Ou Menu (⋯) → Extensions → Gérer les extensions

2. **Activer le Mode Développeur**
   - Activez l'interrupteur "Mode développeur" en bas à gauche

3. **Recharger l'extension**
   - Trouvez "Speexx AI Solver"
   - Cliquez sur le bouton 🔄 **Recharger**
   - Vérifiez que la version affiche maintenant **2.4.0**

4. **Vérifier le chargement**
   - Ouvrez la page Speexx
   - Ouvrez la Console (F12)
   - Vous devriez voir:
     ```
     ✅ [Speexx AI] Content script chargé v2.4.0 - Mode Lent (3h/exercice)
     ⏱️ Délais configurés: {...}
     📊 Temps total estimé par exercice: ~3 heures
     ```

### Méthode 2: Recharger complètement

1. **Supprimer l'extension**
   - Dans `edge://extensions/`
   - Cliquez sur "Supprimer" sous Speexx AI Solver

2. **Réinstaller**
   - Cliquez sur "Charger l'extension décompressée"
   - Sélectionnez le dossier: `C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver`
   - Vérifiez la version **2.4.0**

## ✅ Tests de Vérification

### Test 1: Version dans la Console

```javascript
// Ouvrir la console sur portal.speexx.com
window.speexxAI.version
// Doit afficher: "2.4.0 - Mode Lent (3h/exercice)"
```

### Test 2: Afficher les Délais

```javascript
window.speexxDebug.getDelays()
// Doit afficher l'objet DELAYS avec les valeurs en millisecondes
```

### Test 3: Résumé des Délais

```javascript
window.speexxAI.getDelaysSummary()
// Doit afficher: "Total estimé: XXX minutes (~3.0h) par exercice"
```

### Test 4: Lancer l'Extension

1. Ouvrez un exercice Speexx
2. Cliquez sur l'icône de l'extension
3. Cliquez sur "Démarrer"
4. Dans les logs, vous devriez voir:
   ```
   🚀 Démarrage de l'automatisation avec llama3.2:latest
   🔍 Analyse de l'exercice dans 10 minutes...
   ```

## 📊 Suivre la Progression

Les logs affichent maintenant le temps d'attente avant chaque action:

```
[Speexx AI] 🔍 Analyse de l'exercice dans 10 minutes...
[Speexx AI] ⏱️ Attente de 30 minutes avant résolution...
[Speexx AI] ⏱️ Attente de 20 minutes avant correction...
[Speexx AI] ⏱️ Attente de 15 minutes après correction...
[Speexx AI] 💡 Solution cliquée (étape 2/4)
[Speexx AI] ⏱️ Attente de 15 minutes après solution...
...
```

## ⚠️ Problèmes Courants

### L'extension utilise encore l'ancienne version

**Solution**: 
1. Fermez TOUS les onglets Speexx
2. Rechargez l'extension dans `edge://extensions/`
3. Rouvrez un nouvel onglet Speexx
4. Vérifiez dans la console: `window.speexxAI.version`

### Les délais ne s'appliquent pas

**Vérification**:
```javascript
// Dans la console
window.speexxDebug.getDelays()
// Les valeurs doivent être en millisecondes (600000 = 10 minutes)
```

### L'extension est trop lente / trop rapide

**Modifier les délais**:
1. Ouvrez `content-ai.js`
2. Modifiez les valeurs dans l'objet `DELAYS` (lignes 14-29)
3. Rechargez l'extension

**Exemple pour 1h par exercice**:
```javascript
const DELAYS = {
  START_EXERCISE: 300000,      // 5 minutes
  OLLAMA_ANALYSIS: 600000,     // 10 minutes
  BEFORE_CORRECTION: 600000,   // 10 minutes
  AFTER_CORRECTION: 300000,    // 5 minutes
  AFTER_SOLUTION: 300000,      // 5 minutes
  BEFORE_REPEAT: 600000,       // 10 minutes
  AFTER_REPEAT: 600000,        // 10 minutes
  FILL_EACH_FIELD: 60000,      // 1 minute
  FINAL_CORRECTION: 300000,    // 5 minutes
  BEFORE_NEXT: 300000          // 5 minutes
};
```

## 📖 Documentation

- `DELAYS_CONFIG.md` - Configuration détaillée des délais
- `WORKFLOW.md` - Fonctionnement de l'extension
- `README.md` - Documentation générale

## 🎯 Utilisation Recommandée

1. **Lancez l'extension en début de journée**
2. **Laissez-la tourner en arrière-plan**
3. **Ne fermez pas l'onglet Speexx**
4. **Surveillez les logs de temps en temps**
5. **L'extension résoudra 8 exercices en 24h** (3h × 8 = 24h)

---

**Version**: 2.4.0  
**Date**: 2026-03-24  
**Temps par exercice**: ~3 heures
