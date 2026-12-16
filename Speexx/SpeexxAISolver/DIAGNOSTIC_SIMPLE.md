# 🔧 Diagnostic - Extension ne se charge pas

## Symptôme
```javascript
console.log('Extension chargée:', typeof startAutomation !== 'undefined' ? '✅' : '❌');
// Résultat: ❌
```

## ✅ Checklist de dépannage

### 1. Vérifier l'URL
- [ ] Êtes-vous sur `https://portal.speexx.com/*` ?
- [ ] L'URL complète commence bien par `https://portal.speexx.com/` ?

### 2. Recharger l'extension PROPREMENT
1. Ouvrir `edge://extensions/`
2. Activer "Mode développeur" en haut à droite
3. Trouver "Speexx AI Solver" (version 2.3.0)
4. Cliquer sur l'icône de **rechargement** (🔄) 
5. Vérifier qu'aucune erreur n'apparaît

### 3. Vérifier les erreurs de l'extension
1. Sur `edge://extensions/`
2. Cliquer sur "Détails" sous Speexx AI Solver
3. Cliquer sur "Afficher les vues" → "service worker" (background)
4. Regarder s'il y a des erreurs dans la console

### 4. Rafraîchir la page Speexx
**IMPORTANT:** Après avoir rechargé l'extension, vous DEVEZ rafraîchir la page Speexx :
- Appuyez sur `F5` ou `Ctrl+R`
- Ou fermez et rouvrez l'onglet

### 5. Vérifier l'injection du script
Dans la console de la page Speexx, tapez :
```javascript
// Vérifier que le script de contenu est chargé
console.log('Scripts:', performance.getEntriesByType('resource')
  .filter(r => r.name.includes('content'))
  .map(r => r.name));

// Vérifier les variables globales
console.log('isRunning:', typeof isRunning);
console.log('startAutomation:', typeof startAutomation);
console.log('log:', typeof log);
```

### 6. Forcer l'injection manuelle (TEST)
Si rien ne fonctionne, testez l'injection manuelle :

1. Ouvrir la console sur `portal.speexx.com`
2. Coller ce code :

```javascript
// Injection manuelle de test
fetch('chrome-extension://' + chrome.runtime.id + '/content-ai.js')
  .then(r => r.text())
  .then(code => {
    eval(code);
    console.log('✅ Script injecté manuellement');
    console.log('startAutomation:', typeof startAutomation);
  })
  .catch(e => console.error('❌ Erreur injection:', e));
```

## 🚨 Si toujours pas de résultat

### Vérifier les permissions
Dans `edge://extensions/` → Détails de l'extension :
- [ ] "Accès au site" doit être sur "Sur des sites spécifiques"
- [ ] `https://portal.speexx.com` doit être listé

### Réinstaller l'extension complètement
1. Supprimer l'extension
2. Redémarrer Edge
3. Réinstaller en mode développeur

### Vérifier la console de la page
Appuyez sur `F12`, allez dans l'onglet "Console" et cherchez :
- Messages commençant par `[Speexx AI]`
- Message "🚀 Speexx AI Solver - Content Script chargé"
- Erreurs en rouge

## 📋 Informations à fournir si le problème persiste

1. Version de Edge : `edge://version/`
2. URL exacte où vous testez
3. Screenshot de `edge://extensions/` montrant l'extension
4. Erreurs dans la console (F12)
5. Erreurs dans le service worker de l'extension
