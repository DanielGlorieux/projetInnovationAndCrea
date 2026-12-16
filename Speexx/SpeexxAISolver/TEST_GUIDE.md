# 🧪 GUIDE DE TEST - Diagnostic Extension

## ⚠️ PROBLÈME ACTUEL
L'extension ne se charge pas. Test console montre :
```javascript
console.log('Extension chargée:', typeof startAutomation !== 'undefined' ? '✅' : '❌');
// Résultat: ❌
```

## 🔍 TEST 1 : Version Minimale

### Étape 1 : Préparer la version de test
```powershell
# Dans le dossier SpeexxAISolver
cp manifest-test.json manifest.json.backup
cp manifest-test.json manifest.json
```

### Étape 2 : Recharger l'extension
1. Ouvrir `edge://extensions/`
2. Mode développeur : ON
3. Cliquer sur 🔄 "Recharger" pour Speexx AI Solver
4. Vérifier : Version doit afficher "2.3.1"

### Étape 3 : Aller sur Speexx
1. Ouvrir `https://portal.speexx.com`
2. **Vous devez voir une boîte VERTE en haut à droite** avec le message "✅ Extension Speexx AI TEST chargée !"

### Étape 4 : Tests dans la console (F12)
```javascript
// Test 1: Vérifier la variable globale
console.log('speexxTest:', window.speexxTest);
// Doit afficher: {loaded: true, version: "2.3.0-test", test: f}

// Test 2: Appeler la fonction de test
window.speexxTest.test();
// Doit afficher une alerte
```

## 📊 RÉSULTATS POSSIBLES

### ✅ CAS 1 : La boîte verte apparaît
**→ L'injection fonctionne, le problème est dans content-ai.js**

**Solution :**
```powershell
# Restaurer le manifest original
cp manifest.json.backup manifest.json

# Chercher l'erreur dans content-ai.js
# Vérifier ligne 854 - caractère bizarre
```

### ❌ CAS 2 : Rien ne se passe
**→ Problème d'injection du content script**

**Causes possibles :**
1. **Pas sur la bonne URL**
   - Vérifier que l'URL commence par `https://portal.speexx.com/`
   - Pas sur `http://` (sans s)

2. **Extension pas rechargée**
   - Supprimer complètement l'extension
   - Redémarrer Edge
   - Réinstaller

3. **Permissions manquantes**
   - Dans edge://extensions/ → Détails
   - Vérifier "Accès au site"
   - Doit être sur "Sur des sites spécifiques"

4. **CSP (Content Security Policy) bloque**
   - Ouvrir F12 → Console
   - Chercher erreurs CSP en rouge
   - Si présent, ajouter dans manifest:
     ```json
     "content_security_policy": {
       "extension_pages": "script-src 'self'; object-src 'self'"
     }
     ```

## 🔧 TEST 2 : Injection Manuelle

Si le TEST 1 échoue, essayez l'injection manuelle :

### Dans la console de portal.speexx.com :
```javascript
// Créer manuellement la boîte verte de test
const testDiv = document.createElement('div');
testDiv.style.cssText = `
  position: fixed;
  top: 10px;
  right: 10px;
  background: #4CAF50;
  color: white;
  padding: 15px 20px;
  border-radius: 5px;
  z-index: 999999;
  font-family: Arial;
`;
testDiv.textContent = '✅ TEST MANUEL OK !';
document.body.appendChild(testDiv);
```

**Si cette boîte apparaît :** Le DOM est accessible, le problème est bien l'extension.

## 🚨 TEST 3 : Vérifier le Service Worker

1. `edge://extensions/`
2. Speexx AI Solver → Détails
3. Cliquer sur "Afficher les vues: service worker"
4. Regarder les erreurs dans la console

**Erreurs courantes :**
- `Failed to fetch` → Problème de réseau/CORS
- `Uncaught SyntaxError` → Erreur de syntaxe dans un fichier
- `Cannot read property` → Variable non définie

## 📝 CHECKLIST FINALE

Avant de continuer le débogage, vérifiez :

- [ ] Edge est à jour (edge://settings/help)
- [ ] Mode développeur activé (edge://extensions/)
- [ ] Extension version 2.3.1 (TEST) ou 2.3.0
- [ ] Sur https://portal.speexx.com (pas http)
- [ ] Page rafraîchie après rechargement extension (F5)
- [ ] Pas d'autre extension qui interfère (désactiver temporairement)
- [ ] Console F12 ouverte pour voir les messages

## 💡 SOLUTION RAPIDE

Si rien ne fonctionne, réinstallation complète :

```powershell
# 1. Sauvegarder
cp manifest.json.backup manifest.json

# 2. Dans Edge: Supprimer l'extension complètement

# 3. Redémarrer Edge

# 4. edge://extensions/ → Charger l'extension décompressée
#    Sélectionner le dossier SpeexxAISolver
```

## 📞 Informations à fournir

Si toujours bloqué, donnez-moi :

1. **Résultat du TEST 1** (boîte verte oui/non)
2. **Screenshot de edge://extensions/** montrant l'extension
3. **Console F12** (screenshot ou copie des erreurs)
4. **Service Worker console** (erreurs s'il y en a)
5. **URL exacte** où vous testez
