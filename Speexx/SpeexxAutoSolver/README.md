# 🎓 Speexx Auto Solver

Extension Microsoft Edge pour automatiser la résolution des exercices sur la plateforme Speexx.

## 📋 Fonctionnalités

Cette extension détecte et résout automatiquement les différents types d'exercices Speexx :

- ✅ **Choix multiples** (Multiple Choice)
- ✅ **Choix unique** (Single Choice)
- ✅ **Texte à trous** (Fill in the blanks)
- ✅ **Glisser-déposer** (Drag and Drop)
- ✅ **Phrases mélangées** (Scrambled Sentences)
- ✅ **Sélection de texte** (Text Marking)
- ✅ **Exercices à toggle** (Alternative Selection)

## 🚀 Installation

### Méthode 1 : Chargement en mode développeur

1. Ouvrez Microsoft Edge
2. Accédez à `edge://extensions/`
3. Activez le **Mode développeur** en bas à gauche
4. Cliquez sur **Charger l'extension décompressée**
5. Sélectionnez le dossier `SpeexxAutoSolver`
6. L'extension est maintenant installée ! 🎉

### Méthode 2 : Via la ligne de commande

```powershell
# Ouvrir Edge avec l'extension
start msedge --load-extension="C:\Users\danie\Desktop\ProjetInno\Speexx\SpeexxAutoSolver"
```

## 📖 Utilisation

1. **Connectez-vous** à votre compte Speexx sur https://portal.speexx.com
2. **Ouvrez un exercice** depuis votre cours
3. **Cliquez sur l'icône** de l'extension dans la barre d'outils Edge
4. **Cliquez sur "▶️ Démarrer l'automatisation"**
5. L'extension va automatiquement :
   - Détecter le type d'exercice
   - Le résoudre
   - Cliquer sur "Correction"
   - Passer à l'exercice suivant
6. Pour arrêter, cliquez sur **"⏹️ Arrêter"**

## ⚙️ Comment ça marche ?

L'extension fonctionne en trois étapes :

### 1. Détection 🔍
Le script analyse la structure HTML de la page pour identifier le type d'exercice en cours.

### 2. Résolution 🎯
Selon le type détecté, l'extension applique la stratégie appropriée :
- Pour les QCM : sélectionne les premières options
- Pour les textes à trous : essaie d'afficher la solution ou remplit avec des valeurs
- Pour le drag & drop : simule les interactions de glisser-déposer

### 3. Navigation ➡️
Après avoir résolu l'exercice, l'extension clique automatiquement sur "Correction" puis "Suivant".

## 🔧 Structure du projet

```
SpeexxAutoSolver/
├── manifest.json       # Configuration de l'extension
├── content.js          # Script principal d'automatisation
├── popup.html          # Interface utilisateur
├── popup.js            # Logique de l'interface
├── icon16.png          # Icône 16x16
├── icon48.png          # Icône 48x48
├── icon128.png         # Icône 128x128
└── README.md           # Documentation
```

## 🛠️ Personnalisation

### Modifier le délai entre les actions

Dans `content.js`, vous pouvez ajuster les délais :

```javascript
// Ligne ~96 : Délai avant de cliquer sur correction
currentTimeout = setTimeout(() => {
  clickCorrection();
}, 1500); // Modifier cette valeur (en millisecondes)

// Ligne ~318 : Délai avant de passer au suivant
currentTimeout = setTimeout(() => {
  clickNext();
}, 2000); // Modifier cette valeur
```

### Ajouter un nouveau type d'exercice

1. Ajoutez la détection dans `detectExerciseType()` :
```javascript
if (document.querySelector('.nouveau-type')) {
  return 'nouveau-type';
}
```

2. Ajoutez la résolution dans `solveExercise()` :
```javascript
case 'nouveau-type':
  solveNouveauType();
  break;
```

3. Créez la fonction de résolution :
```javascript
function solveNouveauType() {
  console.log('✅ Résolution nouveau type...');
  // Votre logique ici
}
```

## ⚠️ Avertissement

Cette extension est conçue à des fins éducatives et de démonstration. L'utilisation d'outils d'automatisation peut être contraire aux conditions d'utilisation de la plateforme Speexx. Utilisez-la de manière responsable et à vos propres risques.

## 🐛 Dépannage

### L'extension ne démarre pas
- Vérifiez que vous êtes bien sur une page `portal.speexx.com`
- Rechargez la page avec F5
- Vérifiez la console (F12) pour les messages d'erreur

### Les exercices ne sont pas résolus
- Certains types d'exercices peuvent ne pas être reconnus
- Ouvrez la console (F12) pour voir les logs
- Le type d'exercice s'affiche dans les logs : "📝 Type d'exercice détecté: ..."

### L'extension s'arrête après quelques exercices
- Vérifiez que le bouton "Suivant" est bien détecté
- Augmentez les délais dans `content.js` si votre connexion est lente

## 📝 Logs de débogage

Ouvrez la console développeur (F12) pour voir les logs détaillés :
- 🚀 Démarrage de l'automatisation
- 🔍 Analyse de l'exercice
- 📝 Type d'exercice détecté
- 🎯 Résolution en cours
- ✅ Actions effectuées
- ➡️ Navigation

## 🤝 Contribution

Pour améliorer cette extension :
1. Identifiez de nouveaux types d'exercices
2. Testez les sélecteurs CSS sur la page
3. Ajoutez la logique dans `content.js`
4. Testez sur plusieurs exercices

## 📄 Licence

Ce projet est fourni "tel quel" sans garantie d'aucune sorte.

---

Développé avec ❤️ pour faciliter l'apprentissage sur Speexx
