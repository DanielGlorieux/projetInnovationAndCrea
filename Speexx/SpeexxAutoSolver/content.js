// Speexx Auto Solver - Content Script
// Ce script détecte et résout automatiquement les différents types d'exercices Speexx

let isRunning = false;
let currentTimeout = null;

// Écouter les messages du popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'start') {
    isRunning = true;
    console.log('🚀 Speexx Auto Solver démarré');
    startAutomation();
  } else if (request.action === 'stop') {
    isRunning = false;
    if (currentTimeout) {
      clearTimeout(currentTimeout);
    }
    console.log('⏹️ Speexx Auto Solver arrêté');
  }
});

// Fonction principale d'automatisation
function startAutomation() {
  if (!isRunning) return;

  console.log('🔍 Analyse de l\'exercice en cours...');
  
  // Attendre que la page soit chargée
  setTimeout(() => {
    const exerciseType = detectExerciseType();
    console.log('📝 Type d\'exercice détecté:', exerciseType);

    if (exerciseType) {
      solveExercise(exerciseType);
    } else {
      console.log('❓ Type d\'exercice non reconnu, réessai dans 2 secondes...');
      currentTimeout = setTimeout(startAutomation, 2000);
    }
  }, 1000);
}

// Détecter le type d'exercice
function detectExerciseType() {
  // Exercices à choix multiples (checkboxes)
  if (document.querySelector('.exercise-multiplechoice, input[type="checkbox"].answer-option')) {
    return 'multiplechoice';
  }

  // Exercices à choix unique (radio buttons)
  if (document.querySelector('.exercise-singlechoice, input[type="radio"].answer-option')) {
    return 'singlechoice';
  }

  // Exercices de texte à trous (input fields)
  if (document.querySelectorAll('input.blank, input.gap-input, .blank-input').length > 0) {
    return 'filltext';
  }

  // Exercices de drag and drop
  if (document.querySelector('.draggable, .droppable, [draggable="true"]')) {
    return 'dragdrop';
  }

  // Exercices de phrases mélangées
  if (document.querySelector('.scrambled-sentence, .word-block, .sentence-part')) {
    return 'scrambled';
  }

  // Exercices de sélection de texte
  if (document.querySelector('.text-mark, .selectable-text, .markable-word')) {
    return 'marktext';
  }

  // Exercices avec toggle/alternatives
  if (document.querySelector('.toggle-blank, .alternative-selector')) {
    return 'toggle';
  }

  return null;
}

// Résoudre l'exercice selon son type
function solveExercise(type) {
  console.log(`🎯 Résolution de l'exercice de type: ${type}`);

  switch(type) {
    case 'multiplechoice':
      solveMultipleChoice();
      break;
    case 'singlechoice':
      solveSingleChoice();
      break;
    case 'filltext':
      solveFillText();
      break;
    case 'dragdrop':
      solveDragDrop();
      break;
    case 'scrambled':
      solveScrambled();
      break;
    case 'marktext':
      solveMarkText();
      break;
    case 'toggle':
      solveToggle();
      break;
    default:
      console.log('Type d\'exercice non supporté');
  }

  // Après avoir résolu, cliquer sur correction puis continuer
  currentTimeout = setTimeout(() => {
    clickCorrection();
  }, 1500);
}

// Résoudre les exercices à choix multiples
function solveMultipleChoice() {
  console.log('✅ Résolution choix multiples...');
  
  // Trouver toutes les options de réponse
  const checkboxes = document.querySelectorAll('input[type="checkbox"].answer-option, .answer-checkbox input[type="checkbox"]');
  
  if (checkboxes.length === 0) {
    // Chercher une structure alternative
    const answerDivs = document.querySelectorAll('.answer-option, .multiple-choice-option');
    answerDivs.forEach((div, index) => {
      // Stratégie: cocher de manière aléatoire ou les deux premières options
      if (index < 2) {
        div.click();
      }
    });
  } else {
    // Cocher les deux premières cases (stratégie simple)
    checkboxes.forEach((checkbox, index) => {
      if (index < 2 && !checkbox.checked) {
        checkbox.click();
      }
    });
  }
}

// Résoudre les exercices à choix unique
function solveSingleChoice() {
  console.log('✅ Résolution choix unique...');
  
  const radios = document.querySelectorAll('input[type="radio"].answer-option, .answer-radio input[type="radio"]');
  
  if (radios.length === 0) {
    // Chercher une structure alternative
    const answerDivs = document.querySelectorAll('.answer-option, .single-choice-option');
    if (answerDivs.length > 0) {
      answerDivs[0].click(); // Sélectionner la première option
    }
  } else {
    // Sélectionner la première option non cochée
    const unchecked = Array.from(radios).find(r => !r.checked);
    if (unchecked) {
      unchecked.click();
    } else if (radios[0]) {
      radios[0].click();
    }
  }
}

// Résoudre les exercices à trous
function solveFillText() {
  console.log('✅ Résolution texte à trous...');
  
  // Chercher le bouton "Solution" pour révéler les réponses
  const solutionBtn = findButton(['solution', 'show-solution', 'reveal']);
  
  if (solutionBtn) {
    solutionBtn.click();
    console.log('💡 Solution affichée');
    
    // Attendre que les solutions soient visibles puis les copier
    setTimeout(() => {
      const blanks = document.querySelectorAll('input.blank, input.gap-input, .blank-input, input[data-solution]');
      blanks.forEach(blank => {
        // Essayer de récupérer la solution depuis les attributs data
        const solution = blank.getAttribute('data-solution') || 
                        blank.getAttribute('data-answer') ||
                        blank.placeholder;
        
        if (solution) {
          blank.value = solution;
          blank.dispatchEvent(new Event('input', { bubbles: true }));
          blank.dispatchEvent(new Event('change', { bubbles: true }));
        }
      });
    }, 500);
  } else {
    // Stratégie alternative: remplir avec du texte générique
    const blanks = document.querySelectorAll('input.blank, input.gap-input, .blank-input');
    blanks.forEach((blank, index) => {
      if (!blank.value) {
        blank.value = 'answer'; // Valeur par défaut
        blank.dispatchEvent(new Event('input', { bubbles: true }));
        blank.dispatchEvent(new Event('change', { bubbles: true }));
      }
    });
  }
}

// Résoudre les exercices de drag and drop
function solveDragDrop() {
  console.log('✅ Résolution drag and drop...');
  
  // D'abord essayer d'afficher la solution
  const solutionBtn = findButton(['solution', 'show-solution']);
  if (solutionBtn) {
    solutionBtn.click();
    return;
  }

  // Sinon, essayer de faire les drag and drop
  const draggables = document.querySelectorAll('[draggable="true"], .draggable, .drag-item');
  const droppables = document.querySelectorAll('.droppable, .drop-zone, .drop-target');

  draggables.forEach((draggable, index) => {
    if (droppables[index]) {
      simulateDragDrop(draggable, droppables[index]);
    }
  });
}

// Simuler un drag and drop
function simulateDragDrop(dragElement, dropElement) {
  const dragStartEvent = new DragEvent('dragstart', {
    bubbles: true,
    cancelable: true,
    dataTransfer: new DataTransfer()
  });
  
  const dropEvent = new DragEvent('drop', {
    bubbles: true,
    cancelable: true,
    dataTransfer: new DataTransfer()
  });

  dragElement.dispatchEvent(dragStartEvent);
  dropElement.dispatchEvent(dropEvent);
  
  // Alternative: utiliser les clics si disponible
  dragElement.click();
  setTimeout(() => dropElement.click(), 100);
}

// Résoudre les exercices de phrases mélangées
function solveScrambled() {
  console.log('✅ Résolution phrases mélangées...');
  
  const solutionBtn = findButton(['solution', 'show-solution']);
  if (solutionBtn) {
    solutionBtn.click();
  }
}

// Résoudre les exercices de sélection de texte
function solveMarkText() {
  console.log('✅ Résolution sélection de texte...');
  
  const solutionBtn = findButton(['solution', 'show-solution']);
  if (solutionBtn) {
    solutionBtn.click();
  } else {
    // Sélectionner les premiers mots marquables
    const markableWords = document.querySelectorAll('.markable-word, .selectable-text, [data-markable]');
    markableWords.forEach((word, index) => {
      if (index < 3) { // Sélectionner les 3 premiers
        word.click();
      }
    });
  }
}

// Résoudre les exercices avec toggle
function solveToggle() {
  console.log('✅ Résolution toggle...');
  
  const toggles = document.querySelectorAll('.toggle-blank, .alternative-selector, button[data-toggle]');
  toggles.forEach(toggle => {
    // Cliquer une ou deux fois pour changer l'option
    toggle.click();
  });
}

// Cliquer sur le bouton de correction
function clickCorrection() {
  if (!isRunning) return;

  console.log('🔍 Recherche du bouton de correction...');
  
  const correctionBtn = findButton(['correction', 'check', 'verify', 'valider']);
  
  if (correctionBtn) {
    console.log('✅ Clic sur correction');
    correctionBtn.click();
    
    // Après la correction, attendre et continuer vers l'exercice suivant
    currentTimeout = setTimeout(() => {
      clickNext();
    }, 2000);
  } else {
    // Si pas de bouton correction, passer directement au suivant
    currentTimeout = setTimeout(() => {
      clickNext();
    }, 1000);
  }
}

// Cliquer sur le bouton "Suivant" ou "Continuer"
function clickNext() {
  if (!isRunning) return;

  console.log('➡️ Passage à l\'exercice suivant...');
  
  const nextBtn = findButton(['continue', 'next', 'suivant', 'continuer', 'weiter']);
  
  if (nextBtn) {
    nextBtn.click();
    console.log('✅ Exercice suivant chargé');
    
    // Attendre le chargement puis recommencer
    currentTimeout = setTimeout(() => {
      startAutomation();
    }, 2000);
  } else {
    console.log('✅ Fin de la série d\'exercices ou bouton suivant non trouvé');
    // Réessayer dans 3 secondes au cas où
    currentTimeout = setTimeout(() => {
      startAutomation();
    }, 3000);
  }
}

// Fonction utilitaire pour trouver un bouton par texte ou classe
function findButton(keywords) {
  // Chercher par classe
  for (let keyword of keywords) {
    const btnByClass = document.querySelector(
      `button.${keyword}, 
       button[class*="${keyword}"], 
       a.${keyword}, 
       a[class*="${keyword}"],
       .btn-${keyword},
       #${keyword}`
    );
    if (btnByClass && isVisible(btnByClass)) {
      return btnByClass;
    }
  }

  // Chercher par texte du bouton
  const buttons = document.querySelectorAll('button, a.btn, .button');
  for (let btn of buttons) {
    const text = btn.textContent.toLowerCase().trim();
    for (let keyword of keywords) {
      if (text.includes(keyword.toLowerCase()) && isVisible(btn)) {
        return btn;
      }
    }
  }

  return null;
}

// Vérifier si un élément est visible
function isVisible(element) {
  return element && 
         element.offsetParent !== null && 
         window.getComputedStyle(element).display !== 'none' &&
         window.getComputedStyle(element).visibility !== 'hidden';
}

// Initialiser l'état depuis le storage
chrome.storage.local.get(['isRunning'], function(result) {
  if (result.isRunning) {
    isRunning = true;
    startAutomation();
  }
});

console.log('🎓 Speexx Auto Solver chargé et prêt !');
