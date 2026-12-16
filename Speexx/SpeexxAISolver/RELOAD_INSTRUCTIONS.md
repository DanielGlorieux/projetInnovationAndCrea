# 🔄 Instructions de Rechargement - Extension Speexx AI Solver v2.3.1

## 📋 Étapes de Rechargement Complètes

### 1️⃣ Recharger l'Extension dans Edge
1. Ouvrir Edge et aller à `edge://extensions/`
2. Activer le **Mode développeur** (coin supérieur droit)
3. Cliquer sur le bouton **🔄 Recharger** de l'extension "Speexx AI Solver"
4. **Important:** Fermer l'onglet popup s'il est ouvert

### 2️⃣ Recharger la Page Speexx
1. Aller sur l'onglet Speexx: https://portal.speexx.com/articles/10044725/standard-packet/23679/exercise/1
2. Appuyer sur **F5** ou **Ctrl+R** pour recharger complètement la page
3. Attendre que la page soit totalement chargée

### 3️⃣ Vérifier le Chargement du Content Script
1. Sur la page Speexx, ouvrir la console (F12)
2. Vérifier qu'il y a le message: `✅ [Speexx AI] Content script chargé v2.3.1`
3. Tester dans la console:
```javascript
console.log('Extension chargée:', typeof window.speexxDebug !== 'undefined' ? '✅' : '❌');
console.log('Version:', window.speexxDebug?.version);
```

### 4️⃣ Test Manuel du Content Script
Si le script ne se charge pas automatiquement, le réinjecter manuellement:

**Option A - Via le Popup:**
1. Cliquer sur l'icône de l'extension
2. Cliquer sur **Démarrer** - le script sera automatiquement réinjecté si nécessaire
3. Observer les logs dans le popup

**Option B - Via la Console:**
```javascript
// Test manuel de démarrage
window.speexxDebug.startAutomation();
```

### 5️⃣ Vérifier Ollama
Dans le popup de l'extension:
1. Cliquer sur **🔍 Tester Ollama**
2. Vérifier que le statut Ollama affiche ✓ (vert)
3. Si erreur ✗ (rouge):
   - Ouvrir un terminal
   - Exécuter: `ollama list`
   - Vérifier que `llama3.2:latest` est disponible

## 🐛 Dépannage

### Le Content Script ne se Charge Pas
**Symptôme:** Pas de message dans la console, `typeof window.speexxDebug === 'undefined'`

**Solutions:**
1. **Hard Refresh:** Ctrl+Shift+R sur la page Speexx
2. **Réinjection Manuelle:** Cliquer sur "Démarrer" dans le popup - il réinjectera automatiquement
3. **Redémarrer Edge:** Fermer complètement Edge et le relancer
4. **Supprimer/Réinstaller:**
   - Supprimer l'extension
   - Aller à `edge://extensions/`
   - Cliquer sur "Charger l'extension décompressée"
   - Sélectionner le dossier `SpeexxAISolver`

### L'Extension ne Répond pas aux Clics
**Symptôme:** Aucun effet visuel, pas de logs

**Solutions:**
1. Vérifier dans la console: `window.speexxDebug.version` doit retourner `'2.3.1'`
2. Ouvrir les DevTools du popup (clic droit sur le popup > Inspecter)
3. Vérifier les erreurs dans la console du popup
4. Recharger la page Speexx avec F5

### Ollama ne Répond Pas
**Symptôme:** Statut Ollama ✗ (rouge)

**Solutions:**
```powershell
# Vérifier qu'Ollama est lancé
ollama list

# Tester manuellement
curl http://localhost:11434/api/tags
```

## 📊 Tests de Validation

### Test 1: Content Script Chargé
```javascript
// Dans la console de la page Speexx
console.log('1. Extension chargée:', typeof window.speexxDebug !== 'undefined' ? '✅' : '❌');
console.log('2. Version:', window.speexxDebug?.version);
console.log('3. Fonctions disponibles:', Object.keys(window.speexxDebug || {}));
```

Résultat attendu:
```
1. Extension chargée: ✅
2. Version: 2.3.1
3. Fonctions disponibles: ['startAutomation', 'stopAutomation', 'getStats', 'version']
```

### Test 2: Communication Popup ↔ Content Script
1. Ouvrir le popup
2. Observer les logs dans le popup
3. Cliquer sur "Démarrer"
4. Vérifier dans la console de la page: `📨 [Speexx AI] Message reçu: start`

### Test 3: Workflow Complet
1. Ouvrir un exercice Speexx
2. Cliquer sur "Démarrer" dans le popup
3. Observer dans la console:
   - `🚀 Démarrage de l'automatisation...`
   - `🔍 Analyse de l'exercice...`
   - `📊 Détection du type d'exercice...`
   - Actions sur la page (clics, saisies)

## 🎯 Version Actuelle

- **Manifest:** v2.3.1
- **Content Script:** v2.3.1
- **Fonctionnalités:**
  - ✅ Auto-injection du content script si non chargé
  - ✅ Debug console avec `window.speexxDebug`
  - ✅ Logs détaillés dans la console
  - ✅ Smart Learning Workflow pour tous les exercices
  - ✅ Support des "Scrambled Sentences"

## 📝 Changelog v2.3.1

- ✅ Ajout d'un message de chargement dans la console
- ✅ Exposition de `window.speexxDebug` pour tests console
- ✅ Auto-injection du content script si échec de communication
- ✅ Gestion d'erreur améliorée dans le popup
- ✅ Retour de réponse dans le listener de messages

## 🚀 Utilisation

Une fois rechargé et vérifié:
1. Aller sur un exercice Speexx
2. Cliquer sur l'icône de l'extension
3. Vérifier les statuts (Ollama ✓, Page ✓)
4. Cliquer sur **Démarrer**
5. Observer l'automatisation se faire

---

💡 **Astuce:** Gardez la console ouverte (F12) pour voir les logs en temps réel pendant l'automatisation.
