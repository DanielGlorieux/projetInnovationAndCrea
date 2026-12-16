# 🔧 QUICK FIX - Extension ne charge pas

## Problème
`typeof startAutomation` retourne `'undefined'` = le script ne se charge PAS dans la page.

## ✅ SOLUTIONS PAR ORDRE DE PRIORITÉ

### 1️⃣ VÉRIFIER L'URL DE LA PAGE
Le manifest est configuré pour : `https://portal.speexx.com/*`

**DANS LA CONSOLE F12, taper :**
```javascript
window.location.href
```

**Si l'URL n'est PAS `portal.speexx.com` mais plutôt :**
- `learning.speexx.com`
- `app.speexx.com`
- Autre sous-domaine

→ Le script ne se chargera JAMAIS car le pattern ne correspond pas.

---

### 2️⃣ MODIFIER LE MANIFEST POUR TOUS LES SOUS-DOMAINES

**Éditer `manifest.json` :**
```json
"content_scripts": [
  {
    "matches": ["*://*.speexx.com/*"],
    "js": ["content-ai.js"],
    "run_at": "document_idle"
  }
],
```

**Puis :**
1. Recharger l'extension dans `edge://extensions/`
2. Fermer TOUS les onglets Speexx
3. Rouvrir la page d'exercices
4. F12 → Taper : `typeof startAutomation`

---

### 3️⃣ VÉRIFIER LES ERREURS DANS LA CONSOLE

**F12 → Console → Chercher des lignes rouges**

Si vous voyez des erreurs comme :
- `Unexpected token`
- `Syntax error`
- `Cannot read property...`

→ Il y a un bug dans le code qui empêche le chargement.

---

### 4️⃣ TESTER AVEC UN SCRIPT MINIMAL

**Dans F12 Console, coller ce code :**
```javascript
// Test manuel de chargement
const script = document.createElement('script');
script.textContent = `
  console.log('[TEST] Script injecté manuellement');
  window.testFunction = function() {
    console.log('[TEST] La fonction fonctionne !');
  };
`;
document.head.appendChild(script);

// Vérifier
setTimeout(() => {
  console.log('typeof testFunction:', typeof testFunction);
  if (typeof testFunction === 'function') {
    console.log('✅ L\'injection fonctionne');
  } else {
    console.log('❌ Problème d\'injection');
  }
}, 500);
```

Si `testFunction` est défini → Le problème vient du manifest ou du pattern d'URL.
Si `testFunction` n'est pas défini → Problème de sécurité ou CSP (Content Security Policy).

---

### 5️⃣ VÉRIFIER LES PERMISSIONS EDGE

**Edge → `edge://extensions/` → Speexx AI Solver → "Détails"**

Vérifier que :
- ✅ "Accès au site" = "Sur des sites spécifiques"
- ✅ `https://portal.speexx.com` est listé

**Si ce n'est pas le cas :**
1. Cliquer sur "Accès au site"
2. Choisir "Sur des sites spécifiques"
3. Ajouter `https://portal.speexx.com`
4. Recharger la page

---

### 6️⃣ SOLUTION UNIVERSELLE : INJECTION MANUELLE

Si rien ne fonctionne, modifier le manifest pour utiliser **scripting API** :

**manifest.json :**
```json
{
  "manifest_version": 3,
  "name": "Speexx AI Solver",
  "version": "2.3.1",
  "permissions": [
    "activeTab",
    "scripting"
  ],
  "host_permissions": [
    "*://*.speexx.com/*"
  ],
  "action": {
    "default_popup": "popup.html"
  },
  "background": {
    "service_worker": "background.js"
  }
}
```

**popup-ai.js - Modifier la fonction start :**
```javascript
document.getElementById('start-btn').addEventListener('click', async () => {
  const model = document.getElementById('model-select').value;
  
  // Obtenir l'onglet actif
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  
  // Injecter le script manuellement
  await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    files: ['content-ai.js']
  });
  
  // Envoyer le message de démarrage
  chrome.tabs.sendMessage(tab.id, { action: 'start', model: model });
  
  updateStatus('running', `Automatisation démarrée (${model})`);
});
```

---

## 🧪 DIAGNOSTIC RAPIDE

**Dans F12 Console, copier-coller :**
```javascript
console.log('=== DIAGNOSTIC SPEEXX AI ===');
console.log('1. URL actuelle:', window.location.href);
console.log('2. Extension chargée:', typeof startAutomation !== 'undefined' ? '✅' : '❌');
console.log('3. Chrome runtime:', typeof chrome !== 'undefined' ? '✅' : '❌');
console.log('4. Scripts dans la page:', document.querySelectorAll('script').length);
console.log('===========================');
```

**Envoyer le résultat pour diagnostic.**
