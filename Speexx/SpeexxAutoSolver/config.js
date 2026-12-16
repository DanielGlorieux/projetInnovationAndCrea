// Configuration de l'extension Speexx Auto Solver
// Modifiez ces valeurs pour personnaliser le comportement de l'extension

const CONFIG = {
  // Délais (en millisecondes)
  delays: {
    pageLoad: 1000,           // Attente après chargement de page
    beforeCorrection: 1500,   // Attente avant de cliquer sur correction
    afterCorrection: 2000,    // Attente après correction avant de continuer
    beforeNext: 1000,         // Attente avant de cliquer sur suivant
    afterNext: 2000,          // Attente après avoir cliqué sur suivant
    retry: 2000,              // Délai de réessai si échec
    longRetry: 3000           // Délai de réessai long
  },

  // Stratégies de résolution
  strategies: {
    multipleChoice: {
      selectAll: false,       // Cocher toutes les cases
      selectFirst: 2,         // Nombre de premières options à sélectionner
      random: false           // Sélection aléatoire
    },
    singleChoice: {
      selectFirst: true,      // Sélectionner la première option
      random: false           // Sélection aléatoire
    },
    fillText: {
      useSolution: true,      // Essayer d'afficher la solution d'abord
      defaultValue: 'answer', // Valeur par défaut si pas de solution
      tryPlaceholder: true    // Utiliser le placeholder comme indice
    },
    dragDrop: {
      useSolution: true,      // Essayer d'afficher la solution d'abord
      simulateEvents: true    // Simuler les événements de drag & drop
    }
  },

  // Options de logging
  logging: {
    enabled: true,            // Activer les logs dans la console
    verbose: false,           // Mode verbose (plus de détails)
    emoji: true               // Utiliser des emojis dans les logs
  },

  // Sélecteurs CSS personnalisés
  selectors: {
    buttons: {
      correction: [
        '.btn-correction',
        'button.correction',
        '[data-action="check"]',
        'button:contains("Correction")',
        'button:contains("Check")'
      ],
      solution: [
        '.btn-solution',
        'button.solution',
        '[data-action="solution"]',
        'button:contains("Solution")'
      ],
      next: [
        '.btn-continue',
        '.next-exercise',
        'button:contains("Continue")',
        'button:contains("Continuer")',
        'button:contains("Next")',
        'button:contains("Suivant")'
      ]
    },
    exercises: {
      multipleChoice: [
        '.exercise-multiplechoice',
        'input[type="checkbox"].answer-option',
        '.answer-checkbox'
      ],
      singleChoice: [
        '.exercise-singlechoice',
        'input[type="radio"].answer-option',
        '.answer-radio'
      ],
      fillText: [
        'input.blank',
        'input.gap-input',
        '.blank-input',
        'input[data-solution]'
      ],
      dragDrop: [
        '[draggable="true"]',
        '.draggable',
        '.drag-item'
      ],
      scrambled: [
        '.scrambled-sentence',
        '.word-block',
        '.sentence-part'
      ],
      markText: [
        '.text-mark',
        '.selectable-text',
        '.markable-word'
      ],
      toggle: [
        '.toggle-blank',
        '.alternative-selector',
        'button[data-toggle]'
      ]
    }
  },

  // Comportement
  behavior: {
    autoStart: false,         // Démarrer automatiquement au chargement
    stopOnError: false,       // Arrêter en cas d'erreur
    maxRetries: 3,            // Nombre maximum de tentatives
    pauseBetweenExercises: false, // Pause entre les exercices
    pauseDuration: 5000       // Durée de la pause (si activée)
  },

  // Options avancées
  advanced: {
    clickMultipleTimes: false, // Cliquer plusieurs fois sur les boutons
    clickDelay: 100,          // Délai entre les clics multiples
    simulateHumanBehavior: false, // Ajouter des délais aléatoires
    randomDelayRange: [500, 1500] // Plage de délais aléatoires [min, max]
  }
};

// Exporter la configuration
if (typeof module !== 'undefined' && module.exports) {
  module.exports = CONFIG;
}
