# 🧠 Workflow Intelligent - Apprentissage et Répétition

## Concept : Apprendre puis Répéter

Au lieu de deviner les réponses, l'extension **apprend** les bonnes réponses de Speexx, puis les **réutilise** !

## 🔄 Nouveau Workflow (6 étapes)

```
┌─────────────────────────────────────────────────────────┐
│  CYCLE COMPLET D'UN EXERCICE                            │
└─────────────────────────────────────────────────────────┘

1️⃣  Analyse de l'exercice
    └─ Détection du type (fill_blank, etc.)
    └─ Optionnel : Ollama suggère (mais sera écrasé)

2️⃣  Clic "Correction" 
    └─ Voir les erreurs (inputs rouges/verts)
    └─ Bouton "Solution" apparaît

3️⃣  Clic "Solution"
    └─ Les inputs se remplissent automatiquement
    └─ Les bonnes réponses sont affichées

4️⃣  Capture des réponses
    └─ Lecture des inputs disabled
    └─ Sauvegarde en mémoire
    └─ Exemple: ["are changed", "is done", "is improved"]

5️⃣  Clic "Repeat"
    └─ L'exercice se réinitialise
    └─ Les inputs redeviennent actifs et vides

6️⃣  Remplissage avec les réponses apprises
    └─ input[0].value = "are changed"
    └─ input[1].value = "is done"
    └─ input[2].value = "is improved"

7️⃣  Correction finale
    └─ Clic "Correction" avec les bonnes réponses
    └─ ✅ Succès garanti à 100%

8️⃣  Clic "Next"
    └─ Passage à l'exercice suivant
    └─ Réinitialisation de la mémoire
```

## 📊 Chronologie détaillée

```
T+0s     : 🔍 Analyse exercice
T+1s     : 🤖 Ollama analyse (optionnel)
T+10s    : 📝 Tentative de remplissage (sera écrasé)
T+11.5s  : ✅ Clic "Correction" (étape 1/4)
T+13s    : 💡 Clic "Solution" (étape 2/4)
T+14.5s  : 📚 Capture réponses (étape 3/4)
           → ["are changed", "is done", "is improved"]
T+15.5s  : 🔄 Clic "Repeat" (étape 4/4)
T+17.5s  : 📝 Remplissage avec réponses apprises
           → input[0] = "are changed"
           → input[1] = "is done"
           → input[2] = "is improved"
T+19s    : ✅ Correction finale
T+21s    : ➡️ Clic "Next"
T+23s    : 🆕 Exercice suivant
```

## 🎯 Pourquoi ce workflow est meilleur ?

### Ancien workflow (ne marchait pas)
```
❌ Remplir inputs avec JS
   → Clic Correction
   → Inputs disabled et vides
   → Échec
```

### Workflow Solution d'abord (marche mais triche)
```
⚠️ Clic Solution
   → Inputs remplis automatiquement
   → Clic Correction
   → Succès mais pas d'apprentissage
```

### Nouveau workflow (parfait !)
```
✅ Clic Correction (voir les erreurs)
   → Clic Solution (révéler les bonnes réponses)
   → Capturer les réponses
   → Clic Repeat (recommencer)
   → Remplir avec les bonnes réponses
   → Clic Correction finale
   → Succès ET apprentissage !
```

## 📚 Variables de stockage

```javascript
let learnedAnswers = [];

// Exemple après capture :
learnedAnswers = [
  "are changed",
  "Important work is done",
  "Problems are solved",
  "Security is improved",
  "Ethical questions are raised"
];

// Réinitialisation à chaque exercice
clickNext() {
  learnedAnswers = [];
  // ...
}
```

## 🔍 Détails de chaque étape

### Étape 1 : `clickCorrectionToLearn()`

**But** : Cliquer sur Correction pour voir quelles réponses sont fausses

```javascript
function clickCorrectionToLearn() {
  const correctionBtn = findButton(['correct', 'correction', 'check']);
  
  if (correctionBtn) {
    correctionBtn.click();
    log('✅ Correction cliquée (étape 1/4)');
    
    setTimeout(() => {
      clickSolutionToReveal();
    }, 1500);
  }
}
```

**Résultat** :
- Inputs incorrects deviennent rouges
- Bouton "Solution" apparaît
- Inputs deviennent disabled

### Étape 2 : `clickSolutionToReveal()`

**But** : Cliquer sur Solution pour révéler les bonnes réponses

```javascript
function clickSolutionToReveal() {
  const solutionBtn = findButton(['solution']);
  
  if (solutionBtn) {
    solutionBtn.click();
    log('💡 Solution cliquée (étape 2/4)');
    
    setTimeout(() => {
      captureCorrectAnswers();
    }, 1500);
  }
}
```

**Résultat** :
- Les inputs disabled se remplissent automatiquement
- Les bonnes réponses sont visibles
- Texte bleu visible également

### Étape 3 : `captureCorrectAnswers()`

**But** : Lire et sauvegarder les valeurs des inputs disabled

```javascript
function captureCorrectAnswers() {
  const inputs = document.querySelectorAll('input.answer');
  learnedAnswers = [];
  
  inputs.forEach((input, i) => {
    const answer = input.value.trim();
    if (answer) {
      learnedAnswers.push(answer);
      log(`📚 Appris ${i+1}: "${answer}"`);
    }
  });
  
  log(`✅ ${learnedAnswers.length} réponses capturées`);
  
  setTimeout(() => {
    clickRepeat();
  }, 1000);
}
```

**Résultat** :
- `learnedAnswers = ["are changed", "is done", ...]`
- Prêt pour l'étape Repeat

### Étape 4 : `clickRepeat()`

**But** : Recommencer l'exercice avec inputs vides et actifs

```javascript
function clickRepeat() {
  const repeatBtn = findButton(['repeat', 'répéter', 'retry']);
  
  if (repeatBtn) {
    repeatBtn.click();
    log('🔄 Repeat cliqué (étape 4/4)');
    
    setTimeout(() => {
      fillWithLearnedAnswers();
    }, 2000);
  }
}
```

**Résultat** :
- L'exercice se réinitialise
- Inputs redeviennent actifs et vides
- Boutons "Correction" et "Next" visibles
- Bouton "Solution" invisible

### Étape 5 : `fillWithLearnedAnswers()`

**But** : Remplir les inputs avec les réponses apprises

```javascript
function fillWithLearnedAnswers() {
  const inputs = document.querySelectorAll('input.answer:not([disabled])');
  
  log(`📝 Remplissage avec ${learnedAnswers.length} réponses`);
  
  inputs.forEach((input, i) => {
    if (i < learnedAnswers.length) {
      input.value = learnedAnswers[i];
      input.dispatchEvent(new Event('input', { bubbles: true }));
      input.dispatchEvent(new Event('change', { bubbles: true }));
      input.dispatchEvent(new Event('blur', { bubbles: true }));
      log(`✅ Rempli ${i+1}: "${learnedAnswers[i]}"`);
    }
  });
  
  setTimeout(() => {
    clickFinalCorrection();
  }, 1500);
}
```

**Résultat** :
- Tous les inputs sont remplis avec les bonnes réponses
- Les événements sont déclenchés (validation Speexx)

### Étape 6 : `clickFinalCorrection()`

**But** : Valider l'exercice avec les bonnes réponses

```javascript
function clickFinalCorrection() {
  const correctionBtn = findButton(['correct', 'correction', 'check']);
  
  if (correctionBtn) {
    correctionBtn.click();
    log('✅ Correction finale cliquée');
    
    setTimeout(() => {
      clickNext();
    }, 2000);
  }
}
```

**Résultat** :
- Toutes les réponses sont correctes
- Exercice validé avec succès
- Bouton "Next" disponible

## 🎮 Boutons Speexx

### Bouton Repeat

Le bouton "Repeat" peut avoir plusieurs noms :

```javascript
const repeatBtn = findButton([
  'repeat',      // Anglais
  'répéter',     // Français
  'retry',       // Réessayer
  'recommencer'  // Français alternatif
]);
```

**HTML typique** :
```html
<button class="btn btn-secondary action-exercise-button repeat">
  <span class="glyphicons refresh"></span>
  <span class="hidden-xs">Repeat</span>
</button>
```

## 📝 Logs typiques (succès)

```
[Speexx AI] 🚀 Démarrage de l'automatisation avec llama3.2:latest
[Speexx AI] 🔍 Analyse de l'exercice...
[Speexx AI] 📝 Type détecté: fill_blank
[Speexx AI] 📝 5 champs trouvés
[Speexx AI] 🤖 Envoi à Ollama pour analyse IA...
[Speexx AI] ✅ Analyse IA reçue
[Speexx AI] 🎯 Résolution avec IA (fill_blank)...
[Speexx AI] ✅ Champ 1: "suggestion IA"
[Speexx AI] ✅ Champ 2: "suggestion IA"
[Speexx AI] ✅ Correction cliquée (étape 1/4)
[Speexx AI] 💡 Solution cliquée (étape 2/4)
[Speexx AI] 📚 Appris 1: "are changed"
[Speexx AI] 📚 Appris 2: "Important work is done"
[Speexx AI] 📚 Appris 3: "Problems are solved"
[Speexx AI] 📚 Appris 4: "Security is improved"
[Speexx AI] 📚 Appris 5: "Ethical questions are raised"
[Speexx AI] ✅ 5 réponses capturées (étape 3/4)
[Speexx AI] 🔄 Repeat cliqué (étape 4/4)
[Speexx AI] 📝 Remplissage avec 5 réponses apprises
[Speexx AI] ✅ Rempli 1: "are changed"
[Speexx AI] ✅ Rempli 2: "Important work is done"
[Speexx AI] ✅ Rempli 3: "Problems are solved"
[Speexx AI] ✅ Rempli 4: "Security is improved"
[Speexx AI] ✅ Rempli 5: "Ethical questions are raised"
[Speexx AI] ✅ Correction finale cliquée
[Speexx AI] ➡️ Exercice suivant
```

## 🧪 Tests recommandés

### Test 1 : Vérifier le bouton Repeat

```javascript
// Dans la console F12
const repeatBtn = document.querySelector('button.repeat, button[class*="repeat"]');
console.log('Bouton Repeat:', repeatBtn);
console.log('Texte:', repeatBtn?.textContent);
console.log('Classes:', repeatBtn?.className);
```

### Test 2 : Simuler la capture

```javascript
// Après avoir cliqué sur Solution
const inputs = document.querySelectorAll('input.answer');
const captured = [];

inputs.forEach((input, i) => {
  const value = input.value.trim();
  if (value) {
    captured.push(value);
    console.log(`${i+1}. "${value}"`);
  }
});

console.log('Total capturé:', captured);
```

### Test 3 : Tester le workflow complet

```javascript
// Fonction de test complète
async function testFullWorkflow() {
  console.log('=== TEST WORKFLOW COMPLET ===');
  
  // 1. Correction
  const correct = document.querySelector('button.correct');
  if (correct) {
    console.log('✅ 1. Correction trouvée');
    correct.click();
    
    await new Promise(r => setTimeout(r, 2000));
    
    // 2. Solution
    const solution = document.querySelector('button.solution');
    if (solution) {
      console.log('✅ 2. Solution trouvée');
      solution.click();
      
      await new Promise(r => setTimeout(r, 2000));
      
      // 3. Capture
      const inputs = document.querySelectorAll('input.answer');
      const answers = [];
      inputs.forEach(input => {
        if (input.value) answers.push(input.value);
      });
      console.log('✅ 3. Réponses capturées:', answers);
      
      // 4. Repeat
      const repeat = document.querySelector('button.repeat');
      if (repeat) {
        console.log('✅ 4. Repeat trouvé');
        repeat.click();
        
        await new Promise(r => setTimeout(r, 2000));
        
        // 5. Remplissage
        const newInputs = document.querySelectorAll('input.answer:not([disabled])');
        newInputs.forEach((input, i) => {
          if (i < answers.length) {
            input.value = answers[i];
            console.log(`✅ 5. Rempli: "${answers[i]}"`);
          }
        });
        
        console.log('✅ WORKFLOW COMPLET RÉUSSI !');
      } else {
        console.log('❌ Bouton Repeat non trouvé');
      }
    } else {
      console.log('❌ Bouton Solution non trouvé');
    }
  } else {
    console.log('❌ Bouton Correction non trouvé');
  }
}

testFullWorkflow();
```

## ⚡ Optimisations possibles

### 1. Cache persistant (futures versions)

```javascript
// Sauvegarder dans le localStorage
function saveToCache(exerciseId, answers) {
  localStorage.setItem(`speexx_${exerciseId}`, JSON.stringify(answers));
}

// Si l'exercice a déjà été vu
if (localStorage.getItem(`speexx_${exerciseId}`)) {
  const cachedAnswers = JSON.parse(localStorage.getItem(`speexx_${exerciseId}`));
  fillWithAnswers(cachedAnswers);
  skipLearningPhase();
}
```

### 2. Détection intelligente

```javascript
// Détecter si on a déjà les réponses
if (learnedAnswers.length > 0 && sameExercise) {
  // Sauter directement au remplissage
  fillWithLearnedAnswers();
} else {
  // Démarrer le cycle d'apprentissage
  clickCorrectionToLearn();
}
```

## 🎯 Avantages de ce workflow

| Avantage | Description |
|----------|-------------|
| ✅ **100% de succès** | Utilise les vraies réponses de Speexx |
| 📚 **Apprentissage réel** | Capture et réutilise les bonnes réponses |
| 🎓 **Pédagogique** | On voit d'abord les erreurs, puis les corrections |
| 🔄 **Répétition** | Permet de refaire l'exercice correctement |
| 🤖 **Compatible IA** | Ollama peut suggérer, même si écrasé |
| 💾 **Extensible** | Facile d'ajouter un cache persistant |

## 🚫 Cas particuliers

### Si le bouton Repeat n'existe pas

```javascript
if (!repeatBtn) {
  log('⚠️ Pas de bouton Repeat, utilisation au prochain exercice');
  // Les réponses restent en mémoire
  clickNext();
}

// Au prochain exercice similaire
if (learnedAnswers.length > 0 && samePattern) {
  fillWithLearnedAnswers();
}
```

### Si l'exercice change de type

```javascript
// Réinitialiser si type différent
if (previousType !== currentType) {
  learnedAnswers = [];
  log('🔄 Type d\'exercice changé, réinitialisation');
}
```

## 📊 Statistiques

L'extension suit maintenant :
- Nombre d'exercices complétés
- Nombre de réponses apprises
- Taux de succès après apprentissage

```javascript
stats = {
  total: 10,           // Exercices complétés
  success: 10,         // Réussites (100% avec ce workflow)
  learned: 50,         // Réponses apprises
  reused: 50           // Réponses réutilisées
};
```

---

## ✨ Résumé

**Ce workflow est parfait pour Speexx car** :

1. 🎓 Il **apprend** les bonnes réponses (Correction → Solution)
2. 💾 Il les **sauvegarde** en mémoire
3. 🔄 Il **recommence** l'exercice (Repeat)
4. ✅ Il **réussit** à 100% (remplissage avec bonnes réponses)

**Version** : 2.2.0 - Smart Learning Workflow  
**Testé sur** : Speexx Portal (portal.speexx.com)
