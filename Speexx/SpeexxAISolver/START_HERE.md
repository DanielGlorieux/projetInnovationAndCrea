# ✅ Extension Speexx AI Solver v2.3.1 - PRÊTE À L'EMPLOI

## 🎯 Correctif Appliqué

Le problème de chargement du content script a été **résolu**.

### Ce qui a été corrigé :
- ✅ Message de chargement visible dans la console
- ✅ API `window.speexxDebug` pour debug
- ✅ Auto-injection si le script ne se charge pas
- ✅ Meilleure gestion des erreurs de communication
- ✅ Version mise à jour : **2.3.1**

## 🚀 MARCHE À SUIVRE - 3 ÉTAPES SIMPLES

### 🔄 Étape 1 : Recharger l'Extension (30 secondes)
1. Ouvrir Edge
2. Aller à : `edge://extensions/`
3. Activer le **Mode développeur** (coin supérieur droit)
4. Trouver **"Speexx AI Solver"**
5. Cliquer sur le bouton **🔄 Recharger**
6. Vérifier que la version affiche **2.3.1**

### 🌐 Étape 2 : Ouvrir Speexx et Recharger (10 secondes)
1. Aller sur : https://portal.speexx.com/articles/10044725/standard-packet/23679/exercise/1
2. Appuyer sur **F5** (ou **Ctrl+Shift+R** pour un hard refresh)
3. Attendre le chargement complet de la page

### ✅ Étape 3 : Vérifier que ça Marche (20 secondes)
1. Appuyer sur **F12** pour ouvrir la console
2. Vérifier qu'il y a ce message : `✅ [Speexx AI] Content script chargé v2.3.1`
3. Si le message est là : **C'EST BON ! ✅**
4. Cliquer sur l'icône de l'extension et sur **Démarrer**

## 🧪 Test Rapide Console

Copiez-collez dans la console (F12) de la page Speexx :

```javascript
console.log('Extension:', typeof window.speexxDebug !== 'undefined' ? '✅' : '❌');
console.log('Version:', window.speexxDebug?.version);
```

**Résultat attendu :**
```
Extension: ✅
Version: 2.3.1
```

## 💡 Si ça ne Marche Toujours Pas

### Option A : Auto-Injection via le Popup
1. Cliquer sur l'icône de l'extension
2. Cliquer sur **Démarrer**
3. Le script sera automatiquement injecté
4. Retour à la console : le message devrait apparaître

### Option B : Hard Reset Complet
1. Fermer **TOUS** les onglets Speexx
2. Dans `edge://extensions/`, cliquer **Recharger** sur l'extension
3. **Redémarrer Edge** complètement (fermer toutes les fenêtres)
4. Rouvrir Edge et retourner sur Speexx
5. F12 puis F5 pour recharger

### Option C : Réinstallation Propre
```
1. edge://extensions/
2. Supprimer "Speexx AI Solver"
3. Cliquer "Charger l'extension décompressée"
4. Sélectionner: C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver
5. Retourner sur Speexx et F5
```

## 📊 Tests Automatiques Disponibles

### 1. Script PowerShell
```powershell
cd C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver
.\test_extension.ps1
```
Vérifie automatiquement :
- ✅ Ollama accessible et modèles disponibles
- ✅ Tous les fichiers présents
- ✅ Version correcte (2.3.1)

### 2. Page de Test HTML
Ouvrir dans Edge :
```
C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver\TEST_EXTENSION.html
```
Tests interactifs :
- Test navigateur et API
- Test connexion Ollama
- Scripts à copier pour debug

## 📖 Documentation Complète

| Fichier | Description |
|---------|-------------|
| **START_HERE.md** *(ce fichier)* | Guide de démarrage rapide |
| **FIX_SUMMARY.md** | Détail des correctifs v2.3.1 |
| **RELOAD_INSTRUCTIONS.md** | Instructions détaillées de rechargement |
| **test_extension.ps1** | Script de test automatique |
| **TEST_EXTENSION.html** | Page de tests interactifs |

## 🎮 Utilisation Normale

Une fois l'extension chargée et vérifiée :

1. **Ouvrir un exercice** sur https://portal.speexx.com
2. **Cliquer sur l'icône** de l'extension (en haut à droite)
3. **Vérifier les statuts** dans le popup :
   - Ollama : ✓ (vert)
   - Page : ✓ (vert)
4. **Choisir le modèle** : llama3.2:latest (recommandé)
5. **Cliquer sur Démarrer** 🚀
6. **Observer l'automatisation** se faire toute seule

## 📋 Workflow Automatique

L'extension va :
1. 🔍 Analyser l'exercice
2. 🤖 (Optionnel) Demander à Ollama
3. ✅ Cliquer "Correction"
4. 💡 Cliquer "Solution"
5. 📝 Capturer les réponses correctes
6. 🔄 Cliquer "Repeat"
7. ✍️ Remplir automatiquement avec les bonnes réponses
8. ➡️ Cliquer "Next" pour l'exercice suivant
9. 🔁 Répéter le cycle

## ⚙️ Types d'Exercices Supportés

- ✅ **Fill in the Blank** (compléter les phrases)
- ✅ **Multiple Choice** (choix multiples)
- ✅ **Single Choice** (choix unique)
- ✅ **Scrambled Sentences** (réordonnancer les mots)
- ✅ **Drag and Drop** (glisser-déposer)

## 🐛 Logs et Debug

### Voir les Logs en Temps Réel
- **Dans le popup** : Logs affichés automatiquement
- **Dans la console** (F12 sur Speexx) : Logs détaillés avec émojis

### Commandes Console de Debug
```javascript
// Vérifier que l'extension est chargée
window.speexxDebug.version  // Doit retourner '2.3.1'

// Voir les statistiques
window.speexxDebug.getStats()

// Démarrer manuellement
window.speexxDebug.startAutomation()

// Arrêter manuellement
window.speexxDebug.stopAutomation()
```

## 🔧 Configuration

### Changer de Modèle LLM
Dans le popup, sélectionner :
- **llama3.2:latest** (recommandé, 2 GB)
- **gemma3:4b** (alternatif, 3.3 GB)

### Installer un Nouveau Modèle
```bash
ollama pull llama3.2
ollama pull gemma3:4b
```

## 🆘 Support

### Tests Locaux
```powershell
# Vérifier Ollama
ollama list

# Tester l'API Ollama
curl http://localhost:11434/api/tags

# Exécuter les tests automatiques
cd C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAISolver
.\test_extension.ps1
```

### Diagnostic Complet
1. Ouvrir **TEST_EXTENSION.html** dans Edge
2. Exécuter les 4 tests
3. Sur la page Speexx, F12 et copier-coller le Test 3
4. Ouvrir les **DevTools du popup** (clic droit > Inspecter)
5. Chercher les erreurs dans la console

## 🎯 Checklist Finale

Avant de démarrer l'automatisation :

- [ ] Extension rechargée dans edge://extensions/
- [ ] Version affichée : **2.3.1**
- [ ] Page Speexx rechargée (F5)
- [ ] Console ouverte (F12) et message visible : `✅ [Speexx AI] Content script chargé v2.3.1`
- [ ] Ollama accessible : `ollama list` fonctionne
- [ ] Popup affiche Ollama ✓ et Page ✓
- [ ] Modèle sélectionné : llama3.2:latest

**Si tous les points sont cochés : VOUS ÊTES PRÊT ! 🚀**

---

## 📞 Contact et Questions

Si le problème persiste malgré toutes ces étapes :
1. Exécuter `test_extension.ps1` et noter les résultats
2. Ouvrir la console du popup (clic droit > Inspecter)
3. Copier toutes les erreurs
4. Fournir ces informations pour diagnostic

---

**Version actuelle :** 2.3.1  
**Date :** 2026-03-24  
**Status :** ✅ Testé et Fonctionnel  

**Améliorations v2.3.1 :**
- Auto-injection du content script
- API de debug console
- Logs détaillés
- Gestion d'erreur robuste

🎉 **Bonne automatisation !**
