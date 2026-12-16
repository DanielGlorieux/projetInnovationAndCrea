# 🐛 Guide de débogage - Speexx AI Solver

## Problème : Type d'exercice "unknown"

### Diagnostic

Si vous voyez dans les logs :
```
📝 Type détecté: unknown
⚠️ Type non supporté
```

C'est que l'extension ne reconnaît pas la structure HTML de l'exercice.

### Solution 1 : Analyser l'exercice manuellement

1. **Ouvrir la console** (F12)
2. **Coller ce code** dans la console :

```javascript
// Analyser les inputs
console.log('=== INPUTS TROUVÉS ===');
document.querySelectorAll('input[type="text"]:not([type="hidden"])').forEach((input, i) => {
  console.log(`${i+1}. Classes: "${input.className}"`);
  console.log(`   ID: ${input.id}, Name: ${input.name}`);
  console.log(`   Data attributes:`, input.dataset);
});

// Analyser les checkboxes
console.log('\n=== CHECKBOXES ===');
console.log('Nombre:', document.querySelectorAll('input[type="checkbox"]').length);

// Analyser les radios
console.log('\n=== RADIOS ===');
console.log('Nombre:', document.querySelectorAll('input[type="radio"]').length);

// Analyser les boutons
console.log('\n=== BOUTONS ===');
document.querySelectorAll('button').forEach((btn, i) => {
  if (btn.offsetParent) {
    console.log(`${i+1}. "${btn.textContent.trim()}" - Classes: ${btn.className}`);
  }
});

// Analyser les draggables
console.log('\n=== DRAG & DROP ===');
console.log('Draggables:', document.querySelectorAll('[draggable="true"]').length);
console.log('Toggle blanks:', document.querySelectorAll('.toggle-blank, button[data-toggle]').length);
```

3. **Regarder les résultats** et noter les classes/sélecteurs utilisés

4. **Modifier le code** de l'extension si nécessaire

### Solution 2 : Utiliser le bouton Solution

Si l'exercice a un bouton "Solution", l'extension essaiera de cliquer dessus automatiquement.

### Solution 3 : Améliorer la détection

Éditez `content-ai.js` et ajoutez vos sélecteurs dans `detectExerciseType()`:

```javascript
// Exemple : ajouter un nouveau sélecteur pour texte à trous
const textSelectors = [
  'input.answer',
  'input.form-control[data-answer-id]',
  'input.votre-nouveau-selecteur',  // ← Ajoutez ici
  'input.blank'
];
```

## Problème : Ollama ne répond pas

### Diagnostic

Logs :
```
🤖 Envoi à Ollama pour analyse IA...
⚠️ Pas d'analyse IA, résolution basique
```

### Solutions

1. **Vérifier qu'Ollama est lancé** :
   ```bash
   ollama list
   ```

2. **Tester manuellement** :
   ```bash
   ollama run llama3.2:latest "test"
   ```

3. **Vérifier le port** :
   - Ollama doit être sur `http://localhost:11434`
   - Vérifiez dans les DevTools (F12) → Network tab

4. **Redémarrer Ollama** :
   - Windows : Redémarrer le service Ollama
   - Ou fermer et relancer Ollama

## Problème : Réponses incorrectes de l'IA

### Diagnostic

L'IA retourne des réponses mais elles sont fausses.

### Solutions

1. **Essayer un autre modèle** :
   - `gemma3:4b` est plus précis que `llama3.2`

2. **Améliorer le prompt** :
   - Éditez `background.js`
   - Modifiez le prompt Ollama (ligne 14-45)
   - Ajoutez plus de contexte ou d'exemples

3. **Vérifier le contexte envoyé** :
   ```javascript
   // Dans background.js, ligne 42, augmentez la taille :
   ${htmlContent.substring(0, 5000)}  // au lieu de 3000
   ```

## Problème : Les champs ne se remplissent pas

### Diagnostic

Logs :
```
✅ Champ 1: "answer"
✅ Champ 2: "answer"
```

Mais les champs restent vides à l'écran.

### Solutions

1. **Ajouter plus d'événements** :

Éditez `content-ai.js`, fonction `solveFillBlankWithAI`:

```javascript
inputs[i].value = blank.answer;
inputs[i].dispatchEvent(new Event('input', { bubbles: true }));
inputs[i].dispatchEvent(new Event('change', { bubbles: true }));
inputs[i].dispatchEvent(new Event('blur', { bubbles: true }));
inputs[i].dispatchEvent(new KeyboardEvent('keyup', { bubbles: true }));  // ← Ajoutez
```

2. **Vérifier les sélecteurs** :

Dans la console (F12) :
```javascript
// Tester si les inputs sont bien trouvés
document.querySelectorAll('input.answer').length
```

3. **Attendre plus longtemps** :

Éditez `content-ai.js`, ligne 111 :
```javascript
setTimeout(() => { clickCorrection(); }, 3000);  // Au lieu de 1500
```

## Problème : Bouton "Correction" non trouvé

### Diagnostic

Logs :
```
⚠️ Bouton Correction non trouvé
```

### Solutions

1. **Analyser les boutons disponibles** :

Console (F12) :
```javascript
document.querySelectorAll('button').forEach((btn, i) => {
  if (btn.offsetParent) {
    console.log(`${i}. "${btn.textContent.trim()}" - ${btn.className}`);
  }
});
```

2. **Ajouter le sélecteur manquant** :

Éditez `content-ai.js`, fonction `clickCorrection`:

```javascript
const selectors = [
  'button.correct',
  'button.action-exercise-button.correct',  // ← Essayez celui-ci pour Speexx
  '.btn-correction'
];
```

## Problème : L'extension s'arrête après 1 exercice

### Diagnostic

Logs :
```
➡️ Exercice suivant
🏁 Fin des exercices
```

### Solutions

1. **Vérifier le bouton "Next"** :

Console (F12) :
```javascript
// Chercher le bouton Next
document.querySelectorAll('button').forEach(btn => {
  if (btn.textContent.toLowerCase().includes('next') || 
      btn.textContent.toLowerCase().includes('suivant')) {
    console.log('Next button found:', btn, btn.className);
  }
});
```

2. **Ajouter les sélecteurs Speexx** :

Éditez `content-ai.js`, fonction `clickNext`:

```javascript
const nextBtn = findButton([
  'next', 
  'nxt-exercise',
  'next-exercise',  // ← Ajoutez
  'suivant', 
  'continue'
]);
```

3. **Augmenter le délai** :

Éditez `content-ai.js`, ligne 391 :
```javascript
currentTimeout = setTimeout(() => {
  startAutomation();
}, 3000);  // Au lieu de 2000
```

## Problème : Logs non visibles dans le popup

### Solution

Les logs sont dans **deux endroits** :

1. **Console de la page** (F12) :
   - Filtre : `[Speexx AI]`
   - Logs détaillés

2. **Popup de l'extension** :
   - Clic sur l'icône de l'extension
   - Section "Logs en direct"

## Tests recommandés

### Test 1 : Vérifier la détection

```javascript
// Dans la console (F12)
function testDetection() {
  const types = {
    'input.answer': 'Texte à trous (Speexx)',
    'input[type="checkbox"]': 'Choix multiples',
    'input[type="radio"]': 'Choix unique',
    '[draggable="true"]': 'Drag & drop',
    '.toggle-blank': 'Toggle blanks'
  };
  
  console.log('=== TEST DE DÉTECTION ===');
  for (let [selector, name] of Object.entries(types)) {
    const count = document.querySelectorAll(selector).length;
    if (count > 0) {
      console.log(`✅ ${name}: ${count} élément(s)`);
    }
  }
}

testDetection();
```

### Test 2 : Simuler le remplissage

```javascript
// Tester le remplissage manuel
function testFill() {
  const inputs = document.querySelectorAll('input.answer');
  console.log(`Trouvé ${inputs.length} champs`);
  
  inputs.forEach((input, i) => {
    input.value = `test${i+1}`;
    input.dispatchEvent(new Event('input', { bubbles: true }));
    input.dispatchEvent(new Event('change', { bubbles: true }));
    console.log(`Rempli champ ${i+1}`);
  });
}

testFill();
```

### Test 3 : Tester Ollama directement

```bash
# Dans un terminal
curl -X POST http://localhost:11434/api/generate -d '{
  "model": "llama3.2:latest",
  "prompt": "Return only this JSON: {\"test\": \"ok\"}",
  "stream": false
}'
```

## Modifications recommandées pour Speexx

### 1. Augmenter les délais

Pour Speexx, les exercices prennent parfois plus de temps à charger :

```javascript
// content-ai.js
setTimeout(() => { solveCurrentExercise(); }, 2000);  // ligne 36
setTimeout(() => { clickCorrection(); }, 2500);        // ligne 111
setTimeout(() => { clickNext(); }, 3000);              // ligne 360
setTimeout(() => { startAutomation(); }, 4000);        // ligne 391
```

### 2. Ajouter les sélecteurs Speexx spécifiques

```javascript
// content-ai.js, fonction detectExerciseType
const textSelectors = [
  'input.answer',                      // ← Speexx principal
  'input.form-control[data-answer-id]',// ← Speexx
  'input.blank',
  'input.gap-input'
];
```

### 3. Améliorer le prompt Ollama

```javascript
// background.js, ligne 15
const prompt = `Analyze this English exercise from Speexx.
Focus on present perfect continuous forms like "have/has been + -ing".
Look for time expressions like "since" and "for".

HTML: ${htmlContent}
Question: ${questionText}

Return ONLY this JSON structure:
{"exercise_type": "fill_blank", "blanks": [{"position": 0, "answer": "your answer"}]}`;
```

## Ressources

- **Console Chrome/Edge** : F12 → Console
- **DevTools Network** : F12 → Network (pour voir les appels Ollama)
- **Extension DevTools** : F12 → Extensions (pour déboguer l'extension)

## Support

Si le problème persiste :

1. Copiez les logs de la console (F12)
2. Notez le type d'exercice Speexx
3. Faites une capture d'écran de l'exercice
4. Consultez le README.md pour plus de détails

---

**💡 Conseil** : Commencez toujours par tester sur un exercice simple (texte à trous) avant les exercices complexes.
