# 🚨 GUIDE DE DÉPANNAGE - L'extension ne fait rien

## Problème : L'extension ne réagit pas, aucune interaction visible

---

## ✅ CHECKLIST RAPIDE (À faire dans l'ordre)

### 1. Vérifier que vous êtes sur la bonne page
- ✅ URL doit contenir : `portal.speexx.com`
- ✅ Vous devez être sur une **page d'exercice** (pas la page d'accueil)
- ✅ Les boutons "Correction" et inputs doivent être visibles

### 2. Vérifier l'extension
- ✅ `edge://extensions/` → Speexx AI Solver est **activé**
- ✅ Version affichée : **2.2.0**
- ✅ Aucune erreur affichée

### 3. Recharger la page
- ✅ **F5** pour recharger la page Speexx
- ⚠️ Important : Rechargez APRÈS avoir activé l'extension

### 4. Ouvrir le popup de l'extension
- ✅ Cliquez sur l'icône verte de l'extension
- ✅ Vérifiez : "🤖 Speexx AI Solver [v2.2]"
- ✅ Status Ollama : **✓** (vert)
- ✅ Status Page Speexx : **✓** (vert)

### 5. Tester Ollama
- ✅ Cliquez sur "🔍 Tester Ollama"
- ✅ Doit afficher "✅ Ollama opérationnel"
- ❌ Si erreur : Lancez `ollama serve` dans un terminal

### 6. Démarrer l'automatisation
- ✅ Sélectionnez un modèle (llama3.2 ou gemma3)
- ✅ Cliquez sur "▶️ Démarrer l'automatisation"
- ✅ Le bouton doit devenir "⏹️ Arrêter"

---

## 🔍 DIAGNOSTIC AVANCÉ

### Étape 1 : Ouvrir la console
1. Sur la page Speexx, appuyez sur **F12**
2. Allez dans l'onglet **Console**

### Étape 2 : Coller le script de diagnostic
Copiez-collez ce script dans la console :

```javascript
console.log('=== DIAGNOSTIC RAPIDE ===');
console.log('1. Extension chargée:', typeof startAutomation !== 'undefined' ? '✅' : '❌');
console.log('2. Version 2.2.0:', typeof clickCorrectionToLearn !== 'undefined' ? '✅' : '❌');
console.log('3. Bouton Correction:', document.querySelector('button.correct') ? '✅' : '❌');
console.log('4. Inputs:', document.querySelectorAll('input.answer').length);
```

### Interprétation des résultats

#### ✅ Résultat attendu :
```
=== DIAGNOSTIC RAPIDE ===
1. Extension chargée: ✅
2. Version 2.2.0: ✅
3. Bouton Correction: ✅
4. Inputs: 5
```

#### ❌ Si "Extension chargée: ❌" :
**Problème** : Le content script n'est pas chargé

**Solutions** :
1. Rechargez la page (F5)
2. Vérifiez que l'extension est activée
3. Vérifiez que vous êtes sur `portal.speexx.com`
4. Réinstallez l'extension

#### ❌ Si "Version 2.2.0: ❌" :
**Problème** : Ancienne version encore chargée

**Solutions** :
1. Supprimez l'extension complètement
2. Fermez Edge (ALT+F4)
3. Rouvrez Edge
4. Réinstallez l'extension depuis le dossier SpeexxAISolver

#### ❌ Si "Bouton Correction: ❌" :
**Problème** : Pas sur une page d'exercice

**Solutions** :
1. Allez sur une page avec un exercice
2. Vérifiez que les boutons sont visibles
3. Partagez le HTML de la page

#### ❌ Si "Inputs: 0" :
**Problème** : Pas d'exercice à remplir sur cette page

**Solutions** :
1. Changez de type d'exercice
2. Essayez un exercice avec des champs de texte à compléter

---

## 🧪 TEST MANUEL

Si le diagnostic montre ✅ partout, testez manuellement :

### Dans la console (F12), tapez :
```javascript
isRunning = true;
startAutomation();
```

**Résultat attendu** : Vous devriez voir des logs commencer :
```
[Speexx AI] 🚀 Démarrage de l'automatisation...
[Speexx AI] 🔍 Analyse de l'exercice...
[Speexx AI] 📝 Type détecté: fill_blank
...
```

**Si rien ne se passe** :
1. Vérifiez qu'il n'y a pas d'erreurs en rouge dans la console
2. Partagez-moi les erreurs

---

## 📊 DIAGNOSTIC COMPLET

Pour un diagnostic complet, utilisez le fichier **diagnostic.js** :

1. Ouvrez : `C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver\diagnostic.js`
2. Copiez TOUT le contenu
3. Collez dans la console (F12)
4. Appuyez sur ENTRÉE
5. Partagez-moi les résultats

---

## 🐛 ERREURS COURANTES

### Erreur : "Cannot read property 'click' of null"
**Cause** : Un bouton n'est pas trouvé

**Solution** :
```javascript
// Vérifier quels boutons existent
console.log('Correction:', document.querySelector('button.correct'));
console.log('Solution:', document.querySelector('button.solution'));
console.log('Repeat:', document.querySelector('button.repeat'));
console.log('Next:', document.querySelector('button.nxt-exercise'));
```

### Erreur : "startAutomation is not defined"
**Cause** : Content script pas chargé

**Solution** :
1. F5 (recharger)
2. Vérifier edge://extensions/
3. Réinstaller

### Pas de logs [Speexx AI]
**Cause** : Extension pas démarrée OU content script pas chargé

**Solution** :
1. Cliquer sur "Démarrer" dans le popup
2. OU taper dans console : `isRunning = true; startAutomation();`

---

## 📸 INFORMATIONS À PARTAGER

Si rien ne fonctionne, partagez-moi :

1. **Résultat du diagnostic complet** (diagnostic.js)
2. **Screenshot de la page d'exercice**
3. **Screenshot de la console (F12)** avec les erreurs
4. **Screenshot du popup de l'extension**
5. **URL de la page** (masquez vos données sensibles)

---

## 🔧 SOLUTION ULTIME : Réinstallation propre

Si RIEN ne marche :

### Étape 1 : Nettoyage complet
```
1. edge://extensions/ → Supprimer "Speexx AI Solver"
2. Fermer TOUS les onglets
3. ALT+F4 (fermer Edge complètement)
4. Ouvrir l'Explorateur : C:\Users\danie\AppData\Local\Microsoft\Edge\User Data\Default\Extensions\
5. Supprimer les dossiers liés à l'extension (si présents)
```

### Étape 2 : Vérifier Ollama
```
1. Ouvrir un terminal
2. Taper : ollama list
3. Vérifier que llama3.2:latest ou gemma3:4b est présent
4. Taper : ollama serve
5. Laisser tourner en arrière-plan
```

### Étape 3 : Réinstallation
```
1. Rouvrir Edge
2. edge://extensions/
3. Activer "Mode développeur"
4. "Charger l'extension décompressée"
5. Sélectionner : C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver\
```

### Étape 4 : Test
```
1. Aller sur portal.speexx.com
2. Ouvrir un exercice
3. F12 → Console
4. Taper : console.log(typeof startAutomation)
5. Doit retourner : "function"
```

---

## 📞 BESOIN D'AIDE ?

Partagez-moi :
- ✅ Résultat du diagnostic
- ✅ Erreurs de la console
- ✅ Screenshots

Et je vous aiderai à résoudre le problème ! 🚀

---

**Version** : 2.2.0  
**Date** : 24/03/2026
