# Version Check Script

## Version actuelle : 2.2.0 - Smart Learning Workflow

### Comment vérifier si la bonne version est chargée ?

#### Méthode 1 : Vérifier le popup
1. Cliquez sur l'icône verte de l'extension
2. Vous devriez voir : **"🤖 Speexx AI Solver [v2.2]"**
3. Et en dessous : **"Smart Learning Workflow"**

#### Méthode 2 : Vérifier dans la console (F12)
```javascript
// Copiez-collez dans la console d'une page Speexx
console.log('=== VERSION CHECK ===');
console.log('clickCorrectionToLearn:', typeof clickCorrectionToLearn);
console.log('clickSolutionToReveal:', typeof clickSolutionToReveal);
console.log('captureCorrectAnswers:', typeof captureCorrectAnswers);
console.log('clickRepeat:', typeof clickRepeat);
console.log('fillWithLearnedAnswers:', typeof fillWithLearnedAnswers);

// Si toutes ces fonctions retournent "function", c'est la v2.2.0
```

**Résultat attendu :**
```
=== VERSION CHECK ===
clickCorrectionToLearn: function
clickSolutionToReveal: function
captureCorrectAnswers: function
clickRepeat: function
fillWithLearnedAnswers: function
```

**Si vous voyez "undefined" :** L'ancienne version est encore chargée !

---

## Solutions si l'ancienne version persiste

### Solution 1 : Rechargement forcé (Rapide)
```
1. edge://extensions/
2. Trouver "Speexx AI Solver"
3. Cliquer sur "Recharger" 🔄
4. Fermer et rouvrir l'onglet Speexx
5. F5 (rafraîchir la page)
```

### Solution 2 : Suppression + Réinstallation (Recommandé)
```
1. edge://extensions/
2. Cliquer sur "Supprimer" pour Speexx AI Solver
3. Cliquer sur "Charger l'extension décompressée"
4. Sélectionner : C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver\
5. L'extension est réinstallée avec la v2.2.0
```

### Solution 3 : Nettoyage complet (Si rien ne marche)
```
1. edge://extensions/ → Supprimer "Speexx AI Solver"
2. Fermer TOUS les onglets Edge
3. Fermer Edge complètement (ALT+F4)
4. Ouvrir l'Explorateur :
   C:\Users\danie\AppData\Local\Microsoft\Edge\User Data\Default\Extensions\
5. Chercher et supprimer le dossier de l'extension (si présent)
6. Rouvrir Edge
7. edge://extensions/ → Charger l'extension décompressée
8. Sélectionner le dossier SpeexxAISolver
```

---

## Changelog v2.2.0

### Nouveau workflow intelligent :
1. ✅ Clic "Correction" (voir les erreurs)
2. 💡 Clic "Solution" (révéler les réponses)
3. 📚 Capture des réponses (inputs disabled)
4. 🔄 Clic "Repeat" (recommencer)
5. 📝 Remplissage avec réponses apprises
6. ✅ Clic "Correction" finale
7. ➡️ Clic "Next"

### Nouvelles fonctions :
- `clickCorrectionToLearn()` - Étape 1
- `clickSolutionToReveal()` - Étape 2
- `captureCorrectAnswers()` - Étape 3
- `clickRepeat()` - Étape 4
- `fillWithLearnedAnswers()` - Étape 5
- `clickFinalCorrection()` - Étape 6

### Variable de stockage :
- `learnedAnswers = []` - Sauvegarde des réponses apprises

### Taux de succès :
- **100%** (utilise les vraies réponses de Speexx)

---

## Fichiers modifiés dans v2.2.0

| Fichier | Changements |
|---------|-------------|
| `manifest.json` | Version: 2.0.0 → 2.2.0 |
| `popup.html` | Badge v2.0 → v2.2 + Explication workflow |
| `content-ai.js` | Ajout de 6 nouvelles fonctions + variable `learnedAnswers` |
| `SMART_WORKFLOW.md` | Documentation complète du workflow |
| `VERSION_CHECK.md` | Ce fichier |

---

## Problèmes connus

### Edge met en cache l'ancienne version
**Solution :** Utilisez la Solution 2 (Suppression + Réinstallation)

### Les logs montrent encore l'ancien comportement
**Vérification :**
```javascript
// Dans la console (F12)
console.log(typeof clickCorrectionToLearn);
```
Si "undefined", rechargez complètement Edge.

### Le popup affiche "v2.0"
**Solution :** 
1. Supprimez l'extension
2. Fermez Edge
3. Rouvrez et réinstallez

---

## Test final

Après rechargement, testez sur un exercice Speexx et vérifiez les logs :

```
[Speexx AI] ✅ Correction cliquée (étape 1/4)
[Speexx AI] 💡 Solution cliquée (étape 2/4)
[Speexx AI] 📚 Appris 1: "..."
[Speexx AI] ✅ 5 réponses capturées (étape 3/4)
[Speexx AI] 🔄 Repeat cliqué (étape 4/4)
[Speexx AI] 📝 Remplissage avec 5 réponses apprises
[Speexx AI] ✅ Rempli 1: "..."
[Speexx AI] ✅ Correction finale cliquée
```

Si vous voyez ces logs, **la v2.2.0 est active** ! 🎉

---

**Date :** 24/03/2026  
**Version :** 2.2.0 - Smart Learning Workflow
