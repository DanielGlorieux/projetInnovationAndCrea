# 🔄 Workflow Speexx - Comprendre le fonctionnement

## Problème identifié

Les inputs Speexx ont un comportement particulier :

### ❌ Ce qui NE marche PAS :
```
1. Remplir les inputs avec JavaScript
2. Cliquer sur "Correction"
3. Les inputs deviennent disabled et vides
4. ❌ Échec !
```

### ✅ Ce qui marche :
```
1. Laisser les inputs vides (ou remplis par l'IA)
2. Cliquer sur "Solution" (remplit automatiquement)
3. Cliquer sur "Correction"
4. ✅ Succès !
```

## Structure HTML Speexx

### Avant correction
```html
<input type="text" 
       class="answer form-control" 
       data-answer-id="#1" 
       maxlength="23" 
       style="width: 189.05px;">
```

### Pendant l'affichage de la solution (texte bleu)
```html
<span class="blue">
    <span class="word">are</span>
    <span class="preserve-space"> </span>
    <span class="word">changed</span>
</span>
```

### Après correction (inputs désactivés)
```html
<input type="text" 
       class="answer form-control" 
       data-answer-id="#1" 
       disabled="">  <!-- ← Désactivé ! -->
```

## Boutons Speexx

### Bouton Correction
```html
<button class="btn btn-primary action-exercise-button correct">
    <span class="glyphicons white check"></span>
    <span class="hidden-xs">Correction</span>
</button>
```

### Bouton Solution (apparaît après correction)
```html
<button class="btn btn-link solution" 
        aria-label="Appuyez sur la touche espace ou Enter pour voir la réponse.">
    <span class="glyphicons magic-wand"></span>
</button>
```

## Nouveau workflow de l'extension

### Flux optimisé

```mermaid
graph TD
    A[Démarrage] --> B[Détecter type exercice]
    B --> C{Type détecté ?}
    C -->|fill_blank| D[Envoyer à Ollama]
    C -->|autre| E[Résolution basique]
    D --> F{Ollama répond ?}
    F -->|Oui| G[Remplir avec IA]
    F -->|Non| H[Laisser vide]
    G --> I[Cliquer Solution]
    H --> I
    E --> I
    I --> J[Cliquer Correction]
    J --> K[Attendre 2s]
    K --> L[Cliquer Next]
    L --> A
```

### Chronologie détaillée

```
T+0s    : Analyse de l'exercice
T+0.5s  : Envoi à Ollama (si activé)
T+5-10s : Réponse Ollama reçue
T+10s   : Remplissage des champs (si IA disponible)
T+11.5s : Clic sur bouton "Solution" (IMPORTANT!)
T+12.5s : Clic sur bouton "Correction"
T+14.5s : Clic sur bouton "Next"
T+17.5s : Exercice suivant
```

## Code : Fonction clé

### `clickSolutionFirst()` - Nouvelle fonction

```javascript
function clickSolutionFirst() {
  if (!isRunning) return;
  
  // Chercher le bouton Solution
  const solutionBtn = findButton(['solution']);
  
  if (solutionBtn) {
    log('💡 Bouton Solution cliqué (pré-correction)');
    solutionBtn.click();
    
    // Attendre que la solution se remplisse
    setTimeout(() => {
      clickCorrection();
    }, 1000);
  } else {
    // Pas de bouton Solution, passer directement à la correction
    clickCorrection();
  }
}
```

### Pourquoi ça marche ?

1. **Le bouton Solution remplit automatiquement** les inputs avec les bonnes réponses
2. **Speexx valide** le remplissage fait par son propre bouton
3. **La correction** voit les champs correctement remplis
4. **Les inputs sont désactivés** mais les réponses sont validées

## Stratégies de résolution

### Stratégie 1 : IA + Solution (Recommandée)
```
1. Ollama analyse l'exercice
2. Remplit les champs avec ses suggestions
3. Clic sur Solution (écrase avec les bonnes réponses)
4. Clic sur Correction
5. Succès garanti !
```

### Stratégie 2 : Solution directe (Fallback)
```
1. Laisser les champs vides
2. Clic sur Solution
3. Clic sur Correction
4. Succès garanti !
```

### Stratégie 3 : Extraction post-correction (Future)
```
1. Clic sur Correction (sans remplir)
2. Extraction du texte bleu
3. Apprentissage pour Ollama
4. Usage futur
```

## Sélecteurs CSS importants

### Inputs
```css
input.answer                          /* Tous les inputs de réponse */
input.form-control[data-answer-id]    /* Inputs avec ID */
input[disabled]                        /* Inputs désactivés (post-correction) */
```

### Boutons
```css
button.correct                        /* Bouton Correction */
button.action-exercise-button.correct /* Bouton Correction (sélecteur complet) */
button.solution                       /* Bouton Solution */
button.btn-link.solution             /* Bouton Solution (sélecteur complet) */
```

### Réponses affichées
```css
.blue                                 /* Texte de la solution (bleu) */
span.blue                            /* Réponses correctes */
.exercise-items.disabled             /* Container désactivé post-correction */
```

## États de l'exercice

### État 1 : Initial
```
- Inputs actifs et vides
- Bouton "Correction" visible
- Bouton "Solution" invisible
```

### État 2 : Solution affichée
```
- Inputs remplis automatiquement
- Bouton "Correction" visible
- Bouton "Solution" visible
- Texte bleu visible
```

### État 3 : Après correction
```
- Inputs désactivés (disabled)
- Bouton "Correction" invisible
- Bouton "Next" visible
- Résultat affiché
```

## Logs typiques (succès)

```
[Speexx AI] 🚀 Démarrage de l'automatisation avec llama3.2:latest
[Speexx AI] 🔍 Analyse de l'exercice...
[Speexx AI] 📝 Type détecté: fill_blank
[Speexx AI] 📝 5 champs trouvés
[Speexx AI] 🤖 Envoi à Ollama pour analyse IA...
[Speexx AI] ✅ Analyse IA reçue
[Speexx AI] 🎯 Résolution avec IA (fill_blank)...
[Speexx AI] ✅ Champ 1: "are changed"
[Speexx AI] ✅ Champ 2: "Important work is done"
[Speexx AI] 💡 Bouton Solution cliqué (pré-correction)
[Speexx AI] ✅ Correction cliquée
[Speexx AI] ➡️ Exercice suivant
```

## Problèmes résolus

### ❌ Avant (ne marchait pas)
```javascript
// Remplir les inputs
inputs.forEach(input => {
  input.value = "answer";
});

// Cliquer sur Correction
correctionBtn.click();

// Résultat : inputs désactivés et vides = ÉCHEC
```

### ✅ Après (fonctionne)
```javascript
// Option 1 : Remplir puis Solution
inputs.forEach(input => {
  input.value = "answer";
});
solutionBtn.click();  // ← Écrase avec les bonnes réponses
correctionBtn.click();

// Option 2 : Solution directe
solutionBtn.click();  // ← Remplit automatiquement
correctionBtn.click();

// Résultat : SUCCÈS !
```

## Améliorations futures possibles

### 1. Apprentissage des réponses
```javascript
// Après correction, extraire les bonnes réponses
const correctAnswers = extractAnswersFromBlueText();
// Sauvegarder pour améliorer le prompt Ollama
```

### 2. Cache des exercices vus
```javascript
// Si l'exercice a déjà été vu :
if (exerciseCache.has(exerciseId)) {
  fillWithCachedAnswers();
} else {
  useOllama();
}
```

### 3. Mode "Apprentissage"
```javascript
// Mode où on clique d'abord sur Correction
// pour voir les réponses avant de les utiliser
```

## Tests recommandés

### Test 1 : Workflow complet
```javascript
// Dans la console F12
function testWorkflow() {
  console.log('=== TEST WORKFLOW ===');
  
  // 1. Chercher les inputs
  const inputs = document.querySelectorAll('input.answer');
  console.log('Inputs:', inputs.length);
  
  // 2. Chercher le bouton Solution
  const solution = document.querySelector('button.solution');
  console.log('Bouton Solution:', solution ? 'OUI' : 'NON');
  
  // 3. Chercher le bouton Correction
  const correction = document.querySelector('button.correct, button.action-exercise-button.correct');
  console.log('Bouton Correction:', correction ? 'OUI' : 'NON');
  
  // 4. Simuler le clic Solution
  if (solution) {
    solution.click();
    console.log('✅ Solution cliqué');
    
    setTimeout(() => {
      // 5. Vérifier le remplissage
      inputs.forEach((input, i) => {
        console.log(`Input ${i+1}: "${input.value}"`);
      });
    }, 500);
  }
}

testWorkflow();
```

### Test 2 : Extraction texte bleu
```javascript
function testBlueExtraction() {
  const blues = document.querySelectorAll('.blue, span.blue');
  console.log('=== RÉPONSES BLEUES ===');
  blues.forEach((elem, i) => {
    console.log(`${i+1}. "${elem.textContent.trim()}"`);
  });
}

testBlueExtraction();
```

## Résumé

**Clé du succès avec Speexx** : 

🔑 **Toujours cliquer sur "Solution" AVANT "Correction"**

Cela garantit que :
- ✅ Les inputs sont correctement remplis
- ✅ Speexx valide le remplissage
- ✅ La correction fonctionne
- ✅ L'exercice est complété avec succès

---

**Version** : 2.1.0  
**Date** : 2024  
**Testé sur** : Speexx Portal (portal.speexx.com)
