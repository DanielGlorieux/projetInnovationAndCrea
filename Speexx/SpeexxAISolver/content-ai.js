// Content Script AI pour Speexx AI Solver
// Résolution intelligente d'exercices avec Ollama LLM

console.log('✅ [Speexx AI] Content script chargé v2.4.0 - Mode Lent (3h/exercice)');

let isRunning = false;
let currentTimeout = null;
let currentModel = 'llama3.2:latest';
let stats = { total: 0, success: 0 };
let learnedAnswers = []; // Stockage des réponses apprises (fill_blank)
let learnedScrambledOrder = []; // Stockage de l'ordre des blocs (scrambled sentences)

// ⏱️ CONFIGURATION DES DÉLAIS - MODE TRÈS LENT (3h par exercice)
const DELAYS = {
  // Délais principaux (en millisecondes)
  START_EXERCISE: 600000,      // 10 minutes avant de démarrer l'analyse
  OLLAMA_ANALYSIS: 1800000,    // 30 minutes pour l'analyse Ollama
  AFTER_SOLVE: 900000,         // 15 minutes après la tentative de résolution
  BEFORE_CORRECTION: 1200000,  // 20 minutes avant de cliquer Correction
  AFTER_CORRECTION: 900000,    // 15 minutes après Correction
  BEFORE_SOLUTION: 600000,     // 10 minutes avant de cliquer Solution
  AFTER_SOLUTION: 900000,      // 15 minutes après Solution
  BEFORE_REPEAT: 1200000,      // 20 minutes avant de cliquer Repeat
  AFTER_REPEAT: 1800000,       // 30 minutes après Repeat
  BEFORE_FILL: 900000,         // 15 minutes avant de remplir
  FILL_EACH_FIELD: 120000,     // 2 minutes entre chaque champ
  FINAL_CORRECTION: 600000,    // 10 minutes avant correction finale
  BEFORE_NEXT: 900000          // 15 minutes avant Next
  // Total approximatif: ~3 heures par exercice
};

// Exposer pour debug console
window.speexxDebug = {
  startAutomation: () => {
    isRunning = true;
    startAutomation();
  },
  stopAutomation: () => {
    isRunning = false;
    if (currentTimeout) clearTimeout(currentTimeout);
  },
  getStats: () => stats,
  getDelays: () => DELAYS,
  version: '2.4.0 - Mode Lent (3h/exercice)'
};

// Écouter les messages du popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  console.log('📨 [Speexx AI] Message reçu:', request.action);
  
  if (request.action === 'start') {
    isRunning = true;
    currentModel = request.model || 'llama3.2:latest';
    log('🚀 Démarrage de l\'automatisation avec ' + currentModel);
    startAutomation();
    sendResponse({ success: true });
  } else if (request.action === 'stop') {
    isRunning = false;
    if (currentTimeout) {
      clearTimeout(currentTimeout);
    }
    log('⏹️ Arrêt de l\'automatisation');
    sendResponse({ success: true });
  }
  return true; // Indique qu'on va répondre de manière asynchrone
});

// Fonction principale d'automatisation
function startAutomation() {
  if (!isRunning) return;

  log(`🔍 Analyse de l'exercice dans ${DELAYS.START_EXERCISE/60000} minutes...`);
  
  setTimeout(() => {
    solveCurrentExercise();
  }, DELAYS.START_EXERCISE);
}

// Résoudre l'exercice actuel
async function solveCurrentExercise() {
  if (!isRunning) return;

  try {
    log('📊 Détection du type d\'exercice...');
    
    // Détecter le type d'exercice
    const exerciseType = detectExerciseType();
    log(`📝 Type détecté: ${exerciseType}`);

    // Récupérer le HTML et la question
    const html = getExerciseHTML();
    const question = getQuestionText();
    
    log('🤖 Envoi à Ollama pour analyse IA...');

    // Demander l'analyse à Ollama via le background script
    chrome.runtime.sendMessage({
      action: 'analyzeWithOllama',
      html: html,
      question: question,
      model: currentModel
    }, (response) => {
      if (response && response.success && response.data) {
        log('✅ Analyse IA reçue');
        console.log('Analyse:', response.data);
        
        log(`⏱️ Attente de ${DELAYS.OLLAMA_ANALYSIS/60000} minutes avant résolution...`);
        setTimeout(() => {
          // Résoudre selon l'analyse
          solveWithAnalysis(response.data, exerciseType);
        }, DELAYS.OLLAMA_ANALYSIS);
      } else {
        log('⚠️ Pas d\'analyse IA, résolution basique');
        // Fallback sans IA
        setTimeout(() => {
          solveBasic(exerciseType);
        }, DELAYS.OLLAMA_ANALYSIS);
      }
    });

  } catch (error) {
    log('❌ Erreur: ' + error.message);
    console.error(error);
    
    // Fallback
    const exerciseType = detectExerciseType();
    solveBasic(exerciseType);
  }
}

// Résoudre avec l'analyse de l'IA
function solveWithAnalysis(analysis, detectedType) {
  const type = analysis.exercise_type || detectedType;
  
  log(`🎯 Résolution avec IA (${type})...`);
  
  let success = false;
  
  switch(type) {
    case 'fill_blank':
      success = solveFillBlankWithAI(analysis);
      break;
    case 'multiple_choice':
      success = solveMultipleChoiceWithAI(analysis);
      break;
    case 'single_choice':
      success = solveSingleChoiceWithAI(analysis);
      break;
    case 'drag_drop':
      success = solveDragDropBasic();
      break;
    default:
      success = solveBasic(type);
  }
  
  updateStats(success);
  
  // Workflow Speexx intelligent : Correction → Solution → Apprentissage → Repeat
  log(`⏱️ Attente de ${DELAYS.BEFORE_CORRECTION/60000} minutes avant correction...`);
  currentTimeout = setTimeout(() => {
    clickCorrectionToLearn();
  }, DELAYS.BEFORE_CORRECTION);
}

// ÉTAPE 1 : Cliquer sur Correction pour voir les erreurs
function clickCorrectionToLearn() {
  if (!isRunning) return;
  
  const correctionBtn = findButton(['correct', 'correction', 'check']);
  
  if (correctionBtn) {
    correctionBtn.click();
    log('✅ Correction cliquée (étape 1/4)');
    
    // Attendre que la correction s'affiche
    log(`⏱️ Attente de ${DELAYS.AFTER_CORRECTION/60000} minutes après correction...`);
    currentTimeout = setTimeout(() => {
      clickSolutionToReveal();
    }, DELAYS.AFTER_CORRECTION);
  } else {
    log('⚠️ Bouton Correction non trouvé');
    clickNext();
  }
}

// ÉTAPE 2 : Cliquer sur Solution pour révéler les bonnes réponses
function clickSolutionToReveal() {
  if (!isRunning) return;
  
  const solutionBtn = findButton(['solution']);
  
  if (solutionBtn) {
    solutionBtn.click();
    log('💡 Solution cliquée (étape 2/4)');
    
    // Attendre que les inputs se remplissent
    log(`⏱️ Attente de ${DELAYS.AFTER_SOLUTION/60000} minutes après solution...`);
    currentTimeout = setTimeout(() => {
      captureCorrectAnswers();
    }, DELAYS.AFTER_SOLUTION);
  } else {
    log('⚠️ Bouton Solution non trouvé, passage au Next');
    clickNext();
  }
}

// ÉTAPE 3 : Capturer les réponses des inputs disabled OU l'ordre des scrambled blocks
function captureCorrectAnswers() {
  if (!isRunning) return;
  
  try {
    // Vérifier si c'est un exercice scrambled sentence
    const scrambledSentences = document.querySelectorAll('.scrambled-sentence');
    
    if (scrambledSentences.length > 0) {
      // Capturer l'ordre correct des blocs scrambled
      learnedScrambledOrder = [];
      
      scrambledSentences.forEach((sentence, sentenceIdx) => {
        const blocks = sentence.querySelectorAll('.scrambled-block');
        const blockOrder = [];
        
        blocks.forEach((block, blockIdx) => {
          const blockId = block.getAttribute('data-scrambled-block-id');
          const text = block.textContent.trim();
          blockOrder.push({ id: blockId, text: text, index: blockIdx });
          log(`📚 Sentence ${sentenceIdx+1}, Block ${blockIdx+1}: "${text}" (${blockId})`);
        });
        
        learnedScrambledOrder.push(blockOrder);
      });
      
      log(`✅ ${learnedScrambledOrder.length} phrases scrambled capturées (étape 3/4)`);
      
      // Passer au bouton Repeat
      log(`⏱️ Attente de ${DELAYS.BEFORE_REPEAT/60000} minutes avant repeat...`);
      currentTimeout = setTimeout(() => {
        clickRepeat();
      }, DELAYS.BEFORE_REPEAT);
      return;
    }
    
    // Sinon, chercher les inputs (fill_blank)
    const inputSelectors = [
      'input.answer',
      'input.form-control[data-answer-id]',
      'input.blank'
    ];
    
    let inputs = [];
    for (let selector of inputSelectors) {
      inputs = document.querySelectorAll(selector);
      if (inputs.length > 0) break;
    }
    
    if (inputs.length > 0) {
      learnedAnswers = []; // Réinitialiser
      
      inputs.forEach((input, i) => {
        const answer = input.value.trim();
        if (answer) {
          learnedAnswers.push(answer);
          log(`📚 Appris ${i+1}: "${answer}"`);
        }
      });
      
      log(`✅ ${learnedAnswers.length} réponses capturées (étape 3/4)`);
      
      // Passer au bouton Repeat
      log(`⏱️ Attente de ${DELAYS.BEFORE_REPEAT/60000} minutes avant repeat...`);
      currentTimeout = setTimeout(() => {
        clickRepeat();
      }, DELAYS.BEFORE_REPEAT);
    } else {
      log('⚠️ Aucun input ou scrambled sentence trouvé, passage au Next');
      clickNext();
    }
  } catch (e) {
    log('❌ Erreur capture: ' + e.message);
    clickNext();
  }
}

// ÉTAPE 4 : Cliquer sur Repeat pour recommencer l'exercice
function clickRepeat() {
  if (!isRunning) return;
  
  const repeatBtn = findButton(['repeat', 'répéter', 'retry', 'recommencer']);
  
  if (repeatBtn) {
    repeatBtn.click();
    log('🔄 Repeat cliqué (étape 4/4)');
    
    // Attendre que l'exercice se réinitialise
    log(`⏱️ Attente de ${DELAYS.AFTER_REPEAT/60000} minutes après repeat...`);
    currentTimeout = setTimeout(() => {
      fillWithLearnedAnswers();
    }, DELAYS.AFTER_REPEAT);
  } else {
    log('⚠️ Bouton Repeat non trouvé, utilisation des réponses apprises au prochain exercice');
    clickNext();
  }
}

// ÉTAPE 5 : Remplir avec les réponses apprises
function fillWithLearnedAnswers() {
  if (!isRunning) return;
  
  try {
    // Vérifier si c'est un exercice scrambled sentence
    const scrambledSentences = document.querySelectorAll('.scrambled-sentence');
    
    if (scrambledSentences.length > 0 && learnedScrambledOrder.length > 0) {
      log(`📝 Réorganisation de ${learnedScrambledOrder.length} phrases scrambled`);
      
      // Pour chaque phrase
      scrambledSentences.forEach((sentence, sentenceIdx) => {
        if (sentenceIdx >= learnedScrambledOrder.length) return;
        
        const correctOrder = learnedScrambledOrder[sentenceIdx];
        
        // Réorganiser les blocs dans le bon ordre
        correctOrder.forEach((correctBlock, targetIdx) => {
          const blocks = Array.from(sentence.querySelectorAll('.scrambled-block'));
          
          // Trouver le bloc actuel avec ce blockId
          const currentBlock = blocks.find(b => b.getAttribute('data-scrambled-block-id') === correctBlock.id);
          
          if (currentBlock && blocks[targetIdx] && currentBlock !== blocks[targetIdx]) {
            // Déplacer le bloc à la position correcte via jQuery UI sortable
            try {
              // Méthode 1: Manipulation DOM directe
              if (targetIdx < blocks.length) {
                sentence.insertBefore(currentBlock, blocks[targetIdx]);
                log(`✅ Phrase ${sentenceIdx+1}: Déplacé "${correctBlock.text}" à position ${targetIdx+1}`);
              }
            } catch (dragError) {
              log(`⚠️ Impossible de déplacer "${correctBlock.text}": ${dragError.message}`);
            }
          }
        });
      });
      
      // Déclencher l'événement de mise à jour jQuery UI
      scrambledSentences.forEach(sentence => {
        try {
          // Trigger jQuery UI sortable update event si disponible
          if (window.jQuery && jQuery(sentence).sortable) {
            jQuery(sentence).sortable('refresh');
          }
        } catch (e) {
          // Ignorer si jQuery UI non disponible
        }
      });
      
      // Passer à la correction finale
      log(`⏱️ Attente de ${DELAYS.FINAL_CORRECTION/60000} minutes avant correction finale...`);
      currentTimeout = setTimeout(() => {
        clickFinalCorrection();
      }, DELAYS.FINAL_CORRECTION);
      return;
    }
    
    // Sinon, remplir les inputs (fill_blank)
    if (learnedAnswers.length === 0) {
      log('⚠️ Pas de réponses apprises, passage au Next');
      clickNext();
      return;
    }
    
    // Chercher les inputs (maintenant actifs et vides après Repeat)
    const inputSelectors = [
      'input.answer',
      'input.form-control[data-answer-id]',
      'input.blank'
    ];
    
    let inputs = [];
    for (let selector of inputSelectors) {
      inputs = document.querySelectorAll(selector + ':not([disabled])');
      if (inputs.length > 0) break;
    }
    
    if (inputs.length > 0) {
      log(`📝 Remplissage avec ${learnedAnswers.length} réponses apprises`);
      log(`⏱️ ${DELAYS.FILL_EACH_FIELD/60000} minutes entre chaque champ`);
      
      // Remplir les champs un par un avec délai
      fillFieldsSlowly(inputs, learnedAnswers, 0);
    } else {
      log('⚠️ Aucun input actif trouvé');
      clickNext();
    }
  } catch (e) {
    log('❌ Erreur remplissage: ' + e.message);
    clickNext();
  }
}

// Fonction helper pour remplir les champs lentement
function fillFieldsSlowly(inputs, answers, index) {
  if (!isRunning) return;
  
  if (index >= inputs.length || index >= answers.length) {
    // Tous les champs sont remplis, passer à la correction finale
    log(`⏱️ Attente de ${DELAYS.FINAL_CORRECTION/60000} minutes avant correction finale...`);
    currentTimeout = setTimeout(() => {
      clickFinalCorrection();
    }, DELAYS.FINAL_CORRECTION);
    return;
  }
  
  // Remplir le champ actuel
  const input = inputs[index];
  const answer = answers[index];
  
  input.value = answer;
  input.dispatchEvent(new Event('input', { bubbles: true }));
  input.dispatchEvent(new Event('change', { bubbles: true }));
  input.dispatchEvent(new Event('blur', { bubbles: true }));
  log(`✅ Rempli ${index+1}/${inputs.length}: "${answer}"`);
  
  // Attendre avant de remplir le prochain champ
  log(`⏱️ Attente de ${DELAYS.FILL_EACH_FIELD/60000} minutes avant champ suivant...`);
  currentTimeout = setTimeout(() => {
    fillFieldsSlowly(inputs, answers, index + 1);
  }, DELAYS.FILL_EACH_FIELD);
}

// ÉTAPE 6 : Correction finale avec les bonnes réponses
function clickFinalCorrection() {
  if (!isRunning) return;
  
  const correctionBtn = findButton(['correct', 'correction', 'check']);
  
  if (correctionBtn) {
    correctionBtn.click();
    log('✅ Correction finale cliquée');
    
    // Attendre puis passer au Next
    log(`⏱️ Attente de ${DELAYS.BEFORE_NEXT/60000} minutes avant exercice suivant...`);
    currentTimeout = setTimeout(() => {
      clickNext();
    }, DELAYS.BEFORE_NEXT);
  } else {
    clickNext();
  }
}

// Résoudre texte à trous avec IA
function solveFillBlankWithAI(analysis) {
  try {
    // Speexx utilise plusieurs types de sélecteurs
    const inputSelectors = [
      'input.answer',
      'input.form-control[data-answer-id]',
      'input.blank',
      'input.gap-input',
      'input[type="text"]:not([type="hidden"])'
    ];
    
    let inputs = [];
    for (let selector of inputSelectors) {
      inputs = document.querySelectorAll(selector);
      if (inputs.length > 0) break;
    }
    
    log(`📝 ${inputs.length} champs trouvés`);
    
    if (analysis.blanks && analysis.blanks.length > 0) {
      analysis.blanks.forEach((blank, i) => {
        if (i < inputs.length && blank.answer) {
          inputs[i].value = blank.answer;
          inputs[i].dispatchEvent(new Event('input', { bubbles: true }));
          inputs[i].dispatchEvent(new Event('change', { bubbles: true }));
          inputs[i].dispatchEvent(new Event('blur', { bubbles: true }));
          log(`✅ Champ ${i+1}: "${blank.answer}"`);
        }
      });
      return true;
    }
    
    return false;
  } catch (e) {
    log('❌ Erreur fill blank: ' + e.message);
    return false;
  }
}

// Résoudre choix multiples avec IA
function solveMultipleChoiceWithAI(analysis) {
  try {
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    log(`☑️ ${checkboxes.length} cases trouvées`);
    
    if (analysis.choices && analysis.choices.length > 0) {
      const labels = document.querySelectorAll('label, .answer-text');
      
      analysis.choices.forEach(choice => {
        if (choice.is_correct) {
          const choiceText = choice.text.toLowerCase();
          
          labels.forEach((label, i) => {
            if (label.textContent.toLowerCase().includes(choiceText) && i < checkboxes.length) {
              if (!checkboxes[i].checked) {
                checkboxes[i].click();
                log(`✅ Coché: "${choice.text}"`);
              }
            }
          });
        }
      });
      return true;
    }
    
    return false;
  } catch (e) {
    log('❌ Erreur multiple choice: ' + e.message);
    return false;
  }
}

// Résoudre choix unique avec IA
function solveSingleChoiceWithAI(analysis) {
  try {
    const radios = document.querySelectorAll('input[type="radio"]');
    log(`🔘 ${radios.length} boutons radio trouvés`);
    
    if (analysis.choices && analysis.choices.length > 0) {
      const labels = document.querySelectorAll('label, .answer-text');
      
      for (let choice of analysis.choices) {
        if (choice.is_correct) {
          const choiceText = choice.text.toLowerCase();
          
          for (let i = 0; i < labels.length && i < radios.length; i++) {
            if (labels[i].textContent.toLowerCase().includes(choiceText)) {
              radios[i].click();
              log(`✅ Sélectionné: "${choice.text}"`);
              return true;
            }
          }
        }
      }
    }
    
    return false;
  } catch (e) {
    log('❌ Erreur single choice: ' + e.message);
    return false;
  }
}

// Résolution basique sans IA (fallback)
function solveBasic(type) {
  log(`⚙️ Résolution basique (${type})...`);
  
  let success = false;
  
  switch(type) {
    case 'fill_blank':
      success = solveFillBlankBasic();
      break;
    case 'toggle_blank':
      success = solveToggleBlankBasic();
      break;
    case 'multiple_choice':
      success = solveMultipleChoiceBasic();
      break;
    case 'single_choice':
      success = solveSingleChoiceBasic();
      break;
    case 'drag_drop':
      success = solveDragDropBasic();
      break;
    default:
      log('⚠️ Type non supporté, essai du bouton Solution');
      success = clickSolutionButton();
  }
  
  updateStats(success);
  
  // Workflow Speexx intelligent : Correction → Solution → Apprentissage → Repeat
  log(`⏱️ Attente de ${DELAYS.BEFORE_CORRECTION/60000} minutes avant correction...`);
  currentTimeout = setTimeout(() => {
    clickCorrectionToLearn();
  }, DELAYS.BEFORE_CORRECTION);
}

// Cliquer sur le bouton Solution si disponible
function clickSolutionButton() {
  try {
    const solutionBtn = findButton(['solution']);
    if (solutionBtn) {
      solutionBtn.click();
      log('💡 Bouton Solution cliqué');
      return true;
    }
    return false;
  } catch (e) {
    return false;
  }
}

// Extraire les réponses du texte bleu après correction (alternative)
function extractAnswersFromBlueText() {
  try {
    // Après correction, les réponses apparaissent en bleu (class="blue")
    const blueAnswers = document.querySelectorAll('.blue, span.blue');
    
    if (blueAnswers.length > 0) {
      log(`📘 ${blueAnswers.length} réponses trouvées dans le texte bleu`);
      
      // Extraire le texte de chaque réponse
      const answers = [];
      blueAnswers.forEach((elem, i) => {
        const answer = elem.textContent.trim();
        answers.push(answer);
        log(`  ${i+1}. "${answer}"`);
      });
      
      return answers;
    }
    
    return null;
  } catch (e) {
    log('❌ Erreur extraction texte bleu: ' + e.message);
    return null;
  }
}

// Résoudre toggle blanks (boutons avec alternatives)
function solveToggleBlankBasic() {
  try {
    const toggleBlanks = document.querySelectorAll('.toggle-blank, button[data-toggle], .alternative-button');
    
    if (toggleBlanks.length > 0) {
      toggleBlanks.forEach((btn, i) => {
        btn.click();
        log(`✅ Toggle ${i+1} cliqué`);
      });
      return true;
    }
    
    return false;
  } catch (e) {
    return false;
  }
}

// Fallback basique pour texte à trous
function solveFillBlankBasic() {
  try {
    // Pour Speexx : On laisse les champs vides
    // Le bouton Solution sera cliqué automatiquement juste avant la correction
    
    const inputSelectors = [
      'input.answer',
      'input.form-control[data-answer-id]',
      'input.blank'
    ];
    
    let inputs = [];
    for (let selector of inputSelectors) {
      inputs = document.querySelectorAll(selector);
      if (inputs.length > 0) break;
    }
    
    if (inputs.length > 0) {
      log(`📝 ${inputs.length} champs détectés (seront remplis via Solution)`);
      // Ne rien remplir maintenant, le bouton Solution le fera
      return true;
    }
    
    return false;
  } catch (e) {
    return false;
  }
}

// Fallback basique pour choix multiples
function solveMultipleChoiceBasic() {
  try {
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    for (let i = 0; i < Math.min(2, checkboxes.length); i++) {
      if (!checkboxes[i].checked) {
        checkboxes[i].click();
      }
    }
    log(`✅ ${Math.min(2, checkboxes.length)} cases cochées`);
    return true;
  } catch (e) {
    return false;
  }
}

// Fallback basique pour choix unique
function solveSingleChoiceBasic() {
  try {
    const radios = document.querySelectorAll('input[type="radio"]');
    if (radios.length > 0) {
      radios[0].click();
      log('✅ Première option sélectionnée');
      return true;
    }
    return false;
  } catch (e) {
    return false;
  }
}

// Drag & drop basique
function solveDragDropBasic() {
  try {
    const solutionBtn = findButton(['solution']);
    if (solutionBtn) {
      solutionBtn.click();
      log('💡 Bouton Solution cliqué');
      return true;
    }
    return false;
  } catch (e) {
    return false;
  }
}

// Détecter le type d'exercice
function detectExerciseType() {
  // Speexx utilise des classes spécifiques
  
  // Texte à trous - plusieurs sélecteurs possibles
  const textSelectors = [
    'input.answer',
    'input.form-control[data-answer-id]',
    'input.blank',
    'input.gap-input',
    'input[type="text"]:not([type="hidden"])'
  ];
  
  for (let selector of textSelectors) {
    if (document.querySelectorAll(selector).length > 0) {
      return 'fill_blank';
    }
  }
  
  // Toggle blanks (boutons avec alternatives)
  if (document.querySelectorAll('.toggle-blank, button[data-toggle]').length > 0) {
    return 'toggle_blank';
  }
  
  // Checkboxes
  if (document.querySelectorAll('input[type="checkbox"]').length > 0) {
    return 'multiple_choice';
  }
  
  // Radio buttons
  if (document.querySelectorAll('input[type="radio"]').length > 0) {
    return 'single_choice';
  }
  
  // Drag & drop
  if (document.querySelectorAll('[draggable="true"], .draggable, .drag-item').length > 0) {
    return 'drag_drop';
  }
  
  // Phrases mélangées
  if (document.querySelectorAll('.scrambled-sentence, .word-block').length > 0) {
    return 'scrambled';
  }
  
  return 'unknown';
}

// Récupérer le HTML de l'exercice
function getExerciseHTML() {
  try {
    const container = document.querySelector('.exercise-container, .courseware-exercise, #exercise');
    return container ? container.innerHTML : document.body.innerHTML;
  } catch (e) {
    return document.body.innerHTML;
  }
}

// Récupérer le texte de la question
function getQuestionText() {
  try {
    const selectors = [
      '.exercise-instruction',
      '.question-text',
      '.instruction',
      '[class*="instruction"]'
    ];
    
    for (let selector of selectors) {
      const elem = document.querySelector(selector);
      if (elem && elem.textContent) {
        return elem.textContent.trim();
      }
    }
    
    return '';
  } catch (e) {
    return '';
  }
}

// Cliquer sur correction (ancienne fonction - sera remplacée par le workflow intelligent)
function clickCorrection() {
  if (!isRunning) return;

  // Cette fonction n'est plus utilisée dans le workflow principal
  // Remplacée par clickCorrectionToLearn()
  
  const correctionBtn = findButton(['correct', 'correction', 'check']);
  
  if (correctionBtn) {
    correctionBtn.click();
    log('✅ Correction cliquée');
    
    currentTimeout = setTimeout(() => {
      clickNext();
    }, 2000);
  } else {
    log('⚠️ Bouton Correction non trouvé, passage au suivant');
    currentTimeout = setTimeout(() => {
      clickNext();
    }, 1000);
  }
}

// Cliquer sur suivant
function clickNext() {
  if (!isRunning) return;

  // Réinitialiser les réponses apprises pour le prochain exercice
  learnedAnswers = [];
  learnedScrambledOrder = [];
  
  const nextBtn = findButton(['next', 'nxt-exercise', 'suivant', 'continue']);
  
  if (nextBtn) {
    nextBtn.click();
    log('➡️ Exercice suivant');
    
    log(`⏱️ Attente de ${DELAYS.START_EXERCISE/60000} minutes avant prochain exercice...`);
    currentTimeout = setTimeout(() => {
      startAutomation();
    }, DELAYS.START_EXERCISE);
  } else {
    log('🏁 Fin des exercices');
    isRunning = false;
  }
}

// Trouver un bouton
function findButton(keywords) {
  // D'abord chercher par classe exacte
  for (let keyword of keywords) {
    const selectors = [
      `button.${keyword}`,
      `button.action-exercise-button.${keyword}`,
      `.btn-${keyword}`,
      `button[class*="${keyword}"]`
    ];
    
    for (let selector of selectors) {
      try {
        const btn = document.querySelector(selector);
        if (btn && isVisible(btn)) {
          return btn;
        }
      } catch (e) {
        // Continuer
      }
    }
  }

  // Ensuite chercher par texte
  const buttons = document.querySelectorAll('button, .btn, .button, a.btn');
  for (let btn of buttons) {
    if (!isVisible(btn)) continue;
    
    const text = btn.textContent.toLowerCase().trim();
    for (let keyword of keywords) {
      if (text.includes(keyword.toLowerCase())) {
        return btn;
      }
    }
  }

  return null;
}

// Vérifier si visible
function isVisible(element) {
  return element && 
         element.offsetParent !== null && 
         getComputedStyle(element).display !== 'none';
}

// Mettre à jour les stats
function updateStats(success) {
  stats.total++;
  if (success) stats.success++;
  
  chrome.runtime.sendMessage({
    action: 'stats',
    stats: stats
  });
}

// Logger un message
function log(message) {
  console.log('[Speexx AI]', message);
  chrome.runtime.sendMessage({
    action: 'log',
    message: message
  });
}

// Initialiser
chrome.storage.local.get(['isRunning', 'selectedModel'], function(result) {
  if (result.isRunning) {
    isRunning = true;
    currentModel = result.selectedModel || 'llama3.2:latest';
    startAutomation();
  }
});

// Exposer pour les tests console
window.speexxAI = {
  version: '2.4.0 - Mode Lent (3h/exercice)',
  loaded: true,
  start: () => chrome.runtime.sendMessage({action: 'start', model: currentModel}),
  stop: () => chrome.runtime.sendMessage({action: 'stop'}),
  status: () => ({ isRunning, currentModel, stats, learnedAnswers, delays: DELAYS }),
  getDelaysSummary: () => {
    const totalMinutes = Object.values(DELAYS).reduce((sum, val) => sum + val, 0) / 60000;
    return `Total estimé: ${Math.round(totalMinutes)} minutes (~${(totalMinutes/60).toFixed(1)}h) par exercice`;
  }
};

console.log('[Speexx AI] ✅ Content Script v2.4.0 loaded - Mode TRÈS LENT (3h/exercice)');
console.log('[Speexx AI] ⏱️ Délais configurés:', DELAYS);
console.log('[Speexx AI] 📊 Temps total estimé par exercice: ~3 heures');
