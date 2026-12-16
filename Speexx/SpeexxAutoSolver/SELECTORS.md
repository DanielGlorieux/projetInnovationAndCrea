# Speexx CSS Selectors Reference
# Référence des sélecteurs CSS spécifiques à la plateforme Speexx

## Navigation et boutons principaux

### Boutons d'action
- Correction: `.btn-correction`, `button.correction`, `[data-action="check"]`
- Solution: `.btn-solution`, `button.solution`, `[data-action="solution"]`
- Continuer/Suivant: `.btn-continue`, `.next-exercise`, `button:contains("Continue")`
- Démarrer: `.btn-start`, `button.start`

### Navigation entre exercices
- Container exercices: `.exercises-navigation`, `.exercise-icon`
- Exercice actif: `.exercise-icon.active`
- Prochain exercice: `.next-exercise-arrow`
- Exercice précédent: `.previous-exercise-arrow`

## Types d'exercices

### 1. Choix multiples (Multiple Choice)
```css
.exercise-multiplechoice
input[type="checkbox"].answer-option
.answer-checkbox
.multiple-choice-option
```

### 2. Choix unique (Single Choice)
```css
.exercise-singlechoice
input[type="radio"].answer-option
.answer-radio
.single-choice-option
```

### 3. Texte à trous (Fill in the blanks)
```css
input.blank
input.gap-input
.blank-input
input[data-solution]
input[data-answer]
.text-gap
```

### 4. Glisser-Déposer (Drag & Drop)
```css
[draggable="true"]
.draggable
.drag-item
.droppable
.drop-zone
.drop-target
[data-droppable]
```

### 5. Phrases mélangées (Scrambled Sentences)
```css
.scrambled-sentence
.word-block
.sentence-part
.scrambled-item
[data-word-position]
```

### 6. Sélection de texte (Text Marking)
```css
.text-mark
.selectable-text
.markable-word
[data-markable]
.word-selection
```

### 7. Toggle/Alternatives
```css
.toggle-blank
.alternative-selector
button[data-toggle]
.dropdown-answer
```

### 8. Association/Tableau (Scrambled Table)
```css
.scrambled-table
.table-cell-draggable
.association-exercise
```

## Éléments de feedback

### Résultats
```css
.result-grey      /* Non tenté */
.result-green     /* Correct */
.result-yellow    /* Partiellement correct */
.result-red       /* Incorrect */
```

### Messages d'erreur
```css
.error-message
.feedback-message
.hint-text
```

## Container principal
```css
.courseware-container
.packet-container
.exercise-container
.interaction-area
```

## Données JSON
```javascript
// Variables globales disponibles
JsonValues.packets          // Info sur les exercices
JsonValues.canCheat         // Triche autorisée ?
JsonValues.courseLanguageUsage  // Langue du cours
```

## Attributs data-* importants
```
data-solution     // Solution de l'exercice
data-answer       // Réponse attendue
data-correct      // Valeur correcte
data-ordinal      // Numéro de l'exercice
data-word-id      // ID du mot
data-droppable    // Zone de dépôt
```

## Scripts utiles

### Afficher toutes les classes d'une page
```javascript
const classes = new Set();
document.querySelectorAll('*').forEach(el => {
  el.classList.forEach(c => classes.add(c));
});
console.log(Array.from(classes).sort());
```

### Trouver tous les inputs
```javascript
const inputs = document.querySelectorAll('input:not([type="hidden"])');
inputs.forEach((input, i) => {
  console.log(`${i}: type="${input.type}" class="${input.className}"`);
});
```

### Trouver tous les boutons avec leur texte
```javascript
document.querySelectorAll('button, a.btn, .button').forEach(btn => {
  if (btn.offsetParent !== null) {
    console.log(`"${btn.textContent.trim()}" - ${btn.className}`);
  }
});
```

### Détecter le type d'exercice actuel
```javascript
function detectCurrentExercise() {
  if (document.querySelector('input[type="checkbox"]')) return 'Multiple Choice';
  if (document.querySelector('input[type="radio"]')) return 'Single Choice';
  if (document.querySelector('input.blank')) return 'Fill Text';
  if (document.querySelector('[draggable="true"]')) return 'Drag & Drop';
  return 'Unknown';
}
console.log('Type:', detectCurrentExercise());
```

## Notes importantes

1. Les sélecteurs peuvent varier selon :
   - Le niveau de langue (A1, A2, B1, B2, C1, C2)
   - Le type de cours (Business, General, etc.)
   - La version de la plateforme

2. Toujours vérifier dans la console si un sélecteur fonctionne :
   ```javascript
   document.querySelector('.votre-selecteur')
   ```

3. Utiliser `document.querySelectorAll()` pour obtenir tous les éléments correspondants

4. Préférer les sélecteurs par classe plutôt que par structure DOM

5. Les événements peuvent être attachés dynamiquement, utiliser `.dispatchEvent()`

## Exemples de code

### Remplir tous les champs de texte
```javascript
document.querySelectorAll('input.blank').forEach(input => {
  input.value = 'test';
  input.dispatchEvent(new Event('input', { bubbles: true }));
  input.dispatchEvent(new Event('change', { bubbles: true }));
});
```

### Sélectionner toutes les cases à cocher
```javascript
document.querySelectorAll('input[type="checkbox"]').forEach(cb => {
  if (!cb.checked) cb.click();
});
```

### Simuler un clic sur le bouton de correction
```javascript
const correctionBtn = Array.from(document.querySelectorAll('button'))
  .find(btn => btn.textContent.toLowerCase().includes('correction'));
if (correctionBtn) correctionBtn.click();
```
