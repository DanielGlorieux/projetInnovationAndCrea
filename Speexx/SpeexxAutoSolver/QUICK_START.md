# 🚀 Quick Start - Speexx Auto Solver

## ⚡ Installation rapide (2 minutes)

1. **Ouvrir Edge** → Aller sur `edge://extensions/`
2. **Activer** le "Mode développeur" (en bas à gauche)
3. **Cliquer** sur "Charger l'extension décompressée"
4. **Sélectionner** le dossier : `SpeexxAutoSolver`
5. **C'est prêt !** ✅

## 🎯 Utilisation

1. Aller sur [portal.speexx.com](https://portal.speexx.com)
2. Ouvrir un exercice
3. Cliquer sur l'icône de l'extension (🟢 verte)
4. Cliquer sur "▶️ Démarrer l'automatisation"
5. L'extension fait tout automatiquement ! 🎉

## 📂 Fichiers du projet

```
SpeexxAutoSolver/
├── 📄 manifest.json      → Configuration de l'extension
├── 📄 content.js         → Script d'automatisation principal
├── 📄 popup.html         → Interface utilisateur
├── 📄 popup.js           → Logique de l'interface
├── 🖼️ icon16.png         → Icône 16x16
├── 🖼️ icon48.png         → Icône 48x48
├── 🖼️ icon128.png        → Icône 128x128
├── 📖 README.md          → Documentation complète
├── 📖 guide.html         → Guide visuel d'installation
├── 🔧 analyzer.js        → Outil d'analyse des exercices
├── 📋 SELECTORS.md       → Référence des sélecteurs CSS
└── 📋 QUICK_START.md     → Ce fichier
```

## 🎓 Types d'exercices supportés

| Type | Icône | Status |
|------|-------|--------|
| Choix multiples | ✅ | Supporté |
| Choix unique | 🔘 | Supporté |
| Texte à trous | 📝 | Supporté |
| Glisser-déposer | 🖱️ | Supporté |
| Phrases mélangées | 🔄 | Supporté |
| Sélection de texte | 🎯 | Supporté |
| Toggle/Alternatives | 🔀 | Supporté |

## 🐛 Problèmes courants

### L'extension ne démarre pas
→ Vérifiez que vous êtes sur `portal.speexx.com`

### Les exercices ne sont pas résolus
→ Ouvrez la console (F12) pour voir les logs

### L'extension s'arrête
→ Augmentez les délais dans `content.js` (lignes 96 et 318)

## 🔍 Mode Debug

**Appuyez sur F12** → Onglet **Console** pour voir :
- 🚀 Messages de démarrage
- 📝 Type d'exercice détecté
- ✅ Actions effectuées
- ➡️ Navigation entre exercices

## 📊 Analyser un exercice non reconnu

1. Ouvrez la console (F12)
2. Copiez le contenu de `analyzer.js`
3. Collez dans la console et appuyez sur Entrée
4. L'analyseur affiche toutes les infos de l'exercice

## ⚙️ Personnalisation

### Modifier les délais

Éditez `content.js` :

```javascript
// Ligne 96 - Délai avant correction
setTimeout(() => { clickCorrection(); }, 1500);
// Modifier 1500 en 2000 pour 2 secondes

// Ligne 318 - Délai avant exercice suivant
setTimeout(() => { clickNext(); }, 2000);
// Modifier 2000 en 3000 pour 3 secondes
```

### Ajouter un nouveau type d'exercice

1. **Détection** dans `detectExerciseType()` :
```javascript
if (document.querySelector('.mon-nouveau-type')) {
  return 'nouveau-type';
}
```

2. **Résolution** dans `solveExercise()` :
```javascript
case 'nouveau-type':
  solveNouveauType();
  break;
```

3. **Fonction** de résolution :
```javascript
function solveNouveauType() {
  console.log('✅ Résolution nouveau type...');
  // Votre code ici
}
```

## 🌐 Ressources

- 📖 Documentation complète : `README.md`
- 🎨 Guide visuel : `guide.html` (ouvrir dans un navigateur)
- 🔧 Référence CSS : `SELECTORS.md`
- 🔍 Analyseur : `analyzer.js` (à coller dans la console)

## ⚠️ Important

Cette extension est à usage éducatif. Assurez-vous que son utilisation est conforme aux règles de votre établissement et aux conditions d'utilisation de Speexx.

## 💡 Conseils

- ✅ Testez d'abord sur un exercice
- ✅ Gardez la console ouverte (F12) pour surveiller
- ✅ Arrêtez l'extension si quelque chose ne va pas
- ✅ Utilisez l'analyseur pour comprendre les nouveaux exercices
- ✅ N'hésitez pas à modifier les délais selon votre connexion

## 📞 Besoin d'aide ?

1. Consultez `README.md` pour plus de détails
2. Ouvrez `guide.html` pour un guide visuel
3. Utilisez `analyzer.js` pour débugger
4. Vérifiez les logs dans la console (F12)

---

**🎉 Bonne automatisation avec Speexx Auto Solver !**

Version 1.0.0 - Prêt à l'emploi
