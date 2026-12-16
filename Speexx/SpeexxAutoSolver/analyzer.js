// Speexx Exercise Analyzer
// Script avancé pour analyser la structure réelle des exercices Speexx

(function() {
  console.log('🔍 Analyse de la structure de l\'exercice Speexx...\n');

  // Analyser les données JSON embarquées
  function analyzeJsonValues() {
    if (typeof JsonValues !== 'undefined') {
      console.log('📊 Données JSON trouvées:');
      console.log('  - Type de packet:', JsonValues.packets?.[0]?.interactionType || 'Unknown');
      console.log('  - Titre:', JsonValues.packets?.[0]?.title || 'Unknown');
      console.log('  - Langue du cours:', JsonValues.courseLanguageUsage?.name || 'Unknown');
      console.log('  - Can Cheat:', JsonValues.canCheat);
      return JsonValues;
    }
    return null;
  }

  // Analyser la structure du DOM
  function analyzeDOMStructure() {
    console.log('\n📋 Structure DOM détectée:');

    // Chercher les conteneurs d'exercices
    const exerciseContainers = [
      '.exercise-container',
      '.courseware-exercise',
      '[class*="exercise"]',
      '.interaction-area'
    ];

    exerciseContainers.forEach(selector => {
      const elements = document.querySelectorAll(selector);
      if (elements.length > 0) {
        console.log(`  ✓ ${selector}: ${elements.length} élément(s)`);
      }
    });

    // Analyser les champs de saisie
    const inputs = document.querySelectorAll('input:not([type="hidden"])');
    const textareas = document.querySelectorAll('textarea');
    
    console.log(`\n📝 Champs de saisie:`);
    console.log(`  - Input fields: ${inputs.length}`);
    console.log(`  - Textareas: ${textareas.length}`);

    // Détailler les types d'inputs
    const inputTypes = {};
    inputs.forEach(input => {
      const type = input.type || 'text';
      inputTypes[type] = (inputTypes[type] || 0) + 1;
    });
    
    console.log(`\n  Types d'inputs détectés:`);
    Object.entries(inputTypes).forEach(([type, count]) => {
      console.log(`    - ${type}: ${count}`);
    });

    // Analyser les classes des inputs
    console.log(`\n  Classes d'inputs:`);
    inputs.forEach((input, idx) => {
      if (input.className && idx < 5) {
        console.log(`    ${idx + 1}. "${input.className}"`);
      }
    });
  }

  // Analyser les boutons
  function analyzeButtons() {
    console.log('\n🔘 Boutons disponibles:');
    
    const buttons = document.querySelectorAll('button, a.btn, .button, [role="button"]');
    const buttonInfo = [];

    buttons.forEach(btn => {
      if (btn.offsetParent !== null) { // Visible seulement
        const text = btn.textContent.trim();
        const classes = btn.className;
        if (text || classes) {
          buttonInfo.push({
            text: text.substring(0, 30),
            classes: classes.substring(0, 50)
          });
        }
      }
    });

    buttonInfo.slice(0, 10).forEach((info, idx) => {
      console.log(`  ${idx + 1}. Text: "${info.text}" | Classes: "${info.classes}"`);
    });
  }

  // Analyser les éléments draggables
  function analyzeDraggables() {
    console.log('\n🖱️ Éléments interactifs:');
    
    const draggables = document.querySelectorAll('[draggable="true"], .draggable');
    const droppables = document.querySelectorAll('[data-droppable], .droppable, .drop-zone');
    
    console.log(`  - Draggable elements: ${draggables.length}`);
    console.log(`  - Droppable zones: ${droppables.length}`);

    if (draggables.length > 0) {
      console.log(`  Classes des draggables:`);
      draggables.forEach((elem, idx) => {
        if (idx < 3) {
          console.log(`    ${idx + 1}. "${elem.className}"`);
        }
      });
    }
  }

  // Analyser les attributs data-*
  function analyzeDataAttributes() {
    console.log('\n🏷️ Attributs data-* importants:');
    
    const dataAttrs = new Set();
    const elements = document.querySelectorAll('[class*="exercise"], [class*="answer"], [class*="blank"]');
    
    elements.forEach(elem => {
      Array.from(elem.attributes).forEach(attr => {
        if (attr.name.startsWith('data-')) {
          dataAttrs.add(attr.name);
        }
      });
    });

    if (dataAttrs.size > 0) {
      console.log(`  Attributs trouvés: ${Array.from(dataAttrs).join(', ')}`);
    } else {
      console.log(`  Aucun attribut data-* pertinent trouvé`);
    }
  }

  // Chercher les solutions dans le HTML
  function searchForSolutions() {
    console.log('\n💡 Recherche de solutions:');
    
    // Chercher dans les attributs
    const elementsWithSolution = document.querySelectorAll('[data-solution], [data-answer], [data-correct]');
    
    if (elementsWithSolution.length > 0) {
      console.log(`  ✓ ${elementsWithSolution.length} élément(s) avec attribut de solution`);
      elementsWithSolution.forEach((elem, idx) => {
        if (idx < 3) {
          const solution = elem.getAttribute('data-solution') || 
                          elem.getAttribute('data-answer') || 
                          elem.getAttribute('data-correct');
          console.log(`    ${idx + 1}. Solution: "${solution}"`);
        }
      });
    }

    // Chercher des éléments cachés avec des réponses
    const hiddenInputs = document.querySelectorAll('input[type="hidden"]');
    console.log(`  - Hidden inputs: ${hiddenInputs.length}`);
    
    hiddenInputs.forEach((input, idx) => {
      if (idx < 3 && input.value) {
        console.log(`    ${idx + 1}. Value: "${input.value.substring(0, 30)}"`);
      }
    });
  }

  // Analyser les événements
  function analyzeEvents() {
    console.log('\n⚡ Gestionnaires d\'événements:');
    
    const elementsWithEvents = document.querySelectorAll('[onclick], [onchange], [ondrop]');
    console.log(`  - Éléments avec événements inline: ${elementsWithEvents.length}`);
  }

  // Générer un rapport de détection
  function generateDetectionReport() {
    console.log('\n📊 RAPPORT DE DÉTECTION:');
    console.log('═'.repeat(50));

    const detectedTypes = [];

    // Détecter le type d'exercice
    if (document.querySelectorAll('input[type="checkbox"]').length > 2) {
      detectedTypes.push('Choix Multiples (Multiple Choice)');
    }

    if (document.querySelectorAll('input[type="radio"]').length > 2) {
      detectedTypes.push('Choix Unique (Single Choice)');
    }

    const textInputs = document.querySelectorAll('input[type="text"]:not([type="hidden"])');
    if (textInputs.length > 0) {
      detectedTypes.push(`Texte à trous (${textInputs.length} champs)`);
    }

    if (document.querySelectorAll('[draggable="true"]').length > 0) {
      detectedTypes.push('Glisser-Déposer (Drag & Drop)');
    }

    if (document.querySelector('.word-block, .sentence-part')) {
      detectedTypes.push('Phrases Mélangées (Scrambled)');
    }

    if (detectedTypes.length > 0) {
      console.log('\n✅ Types d\'exercices détectés:');
      detectedTypes.forEach(type => console.log(`   • ${type}`));
    } else {
      console.log('\n❌ Aucun type d\'exercice reconnu');
    }

    console.log('\n═'.repeat(50));
  }

  // Exécuter toutes les analyses
  try {
    analyzeJsonValues();
    analyzeDOMStructure();
    analyzeButtons();
    analyzeDraggables();
    analyzeDataAttributes();
    searchForSolutions();
    analyzeEvents();
    generateDetectionReport();

    console.log('\n✅ Analyse terminée !');
    console.log('💡 Conseil: Copiez ces informations pour améliorer la détection des exercices');
    
  } catch (error) {
    console.error('❌ Erreur lors de l\'analyse:', error);
  }
})();
