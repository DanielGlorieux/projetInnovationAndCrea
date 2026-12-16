// === SCRIPT DE DIAGNOSTIC COMPLET ===
// Copiez-collez ce script dans la console (F12) d'une page Speexx

console.log('╔═══════════════════════════════════════════════════════════╗');
console.log('║  🔍 DIAGNOSTIC EXTENSION SPEEXX AI SOLVER                ║');
console.log('╚═══════════════════════════════════════════════════════════╝');
console.log('');

// 1. Vérifier que le content script est chargé
console.log('1️⃣  CONTENT SCRIPT');
console.log('   Extension chargée:', typeof startAutomation !== 'undefined' ? '✅' : '❌');
console.log('   Fonctions détectées:');
console.log('     - startAutomation:', typeof startAutomation);
console.log('     - clickCorrectionToLearn:', typeof clickCorrectionToLearn);
console.log('     - clickSolutionToReveal:', typeof clickSolutionToReveal);
console.log('     - captureCorrectAnswers:', typeof captureCorrectAnswers);
console.log('     - clickRepeat:', typeof clickRepeat);
console.log('     - fillWithLearnedAnswers:', typeof fillWithLearnedAnswers);
console.log('');

// 2. Vérifier l'état de l'extension
console.log('2️⃣  ÉTAT DE L\'EXTENSION');
if (typeof isRunning !== 'undefined') {
  console.log('   isRunning:', isRunning);
  console.log('   currentModel:', typeof currentModel !== 'undefined' ? currentModel : 'undefined');
  console.log('   learnedAnswers:', typeof learnedAnswers !== 'undefined' ? learnedAnswers : 'undefined');
} else {
  console.log('   ❌ Variables non définies - Content script non chargé');
}
console.log('');

// 3. Vérifier les boutons Speexx
console.log('3️⃣  BOUTONS SPEEXX');
const correctBtn = document.querySelector('button.correct, button.action-exercise-button.correct, button[class*="correct"]');
const solutionBtn = document.querySelector('button.solution, button.btn-link.solution, button[class*="solution"]');
const repeatBtn = document.querySelector('button.repeat, button[class*="repeat"]');
const nextBtn = document.querySelector('button.nxt-exercise, button[class*="next"]');

console.log('   Bouton Correction:', correctBtn ? '✅ Trouvé' : '❌ Non trouvé');
if (correctBtn) {
  console.log('     Classes:', correctBtn.className);
  console.log('     Texte:', correctBtn.textContent.trim());
}

console.log('   Bouton Solution:', solutionBtn ? '✅ Trouvé' : '❌ Non trouvé');
if (solutionBtn) {
  console.log('     Classes:', solutionBtn.className);
  console.log('     Texte:', solutionBtn.textContent.trim());
  console.log('     Visible:', solutionBtn.offsetParent !== null);
}

console.log('   Bouton Repeat:', repeatBtn ? '✅ Trouvé' : '❌ Non trouvé');
if (repeatBtn) {
  console.log('     Classes:', repeatBtn.className);
  console.log('     Texte:', repeatBtn.textContent.trim());
}

console.log('   Bouton Next:', nextBtn ? '✅ Trouvé' : '❌ Non trouvé');
if (nextBtn) {
  console.log('     Classes:', nextBtn.className);
  console.log('     Texte:', nextBtn.textContent.trim());
}
console.log('');

// 4. Vérifier les inputs
console.log('4️⃣  INPUTS');
const inputs = document.querySelectorAll('input.answer');
const inputsForm = document.querySelectorAll('input.form-control[data-answer-id]');
const allInputs = document.querySelectorAll('input');

console.log('   input.answer:', inputs.length);
console.log('   input.form-control[data-answer-id]:', inputsForm.length);
console.log('   Tous les inputs:', allInputs.length);

if (inputs.length > 0) {
  console.log('   Premier input:');
  console.log('     Classes:', inputs[0].className);
  console.log('     Attributs:', inputs[0].attributes);
  console.log('     Disabled:', inputs[0].disabled);
  console.log('     Value:', inputs[0].value);
}
console.log('');

// 5. Vérifier l'URL
console.log('5️⃣  PAGE');
console.log('   URL:', window.location.href);
console.log('   Sur Speexx:', window.location.href.includes('portal.speexx.com') ? '✅' : '❌');
console.log('');

// 6. Test manuel de démarrage
console.log('6️⃣  TEST MANUEL');
console.log('   Pour tester manuellement, tapez:');
console.log('   startAutomation()');
console.log('');

// 7. Vérifier tous les boutons possibles
console.log('7️⃣  TOUS LES BOUTONS DISPONIBLES');
const allButtons = document.querySelectorAll('button');
console.log('   Total de boutons:', allButtons.length);
console.log('   Boutons avec classes:');
allButtons.forEach((btn, i) => {
  if (btn.className) {
    console.log(`     ${i+1}. ${btn.className} → "${btn.textContent.trim().substring(0, 30)}"`);
  }
});
console.log('');

console.log('╔═══════════════════════════════════════════════════════════╗');
console.log('║  📊 FIN DU DIAGNOSTIC                                    ║');
console.log('╚═══════════════════════════════════════════════════════════╝');
console.log('');
console.log('💡 ACTIONS RECOMMANDÉES:');
console.log('');

if (typeof startAutomation === 'undefined') {
  console.log('❌ PROBLÈME: Le content script n\'est pas chargé !');
  console.log('');
  console.log('SOLUTIONS:');
  console.log('1. Rechargez la page (F5)');
  console.log('2. Vérifiez que l\'extension est activée (edge://extensions/)');
  console.log('3. Vérifiez que l\'URL correspond: portal.speexx.com');
  console.log('4. Réinstallez l\'extension');
} else if (!correctBtn) {
  console.log('⚠️  PROBLÈME: Les boutons Speexx ne sont pas trouvés');
  console.log('');
  console.log('SOLUTIONS:');
  console.log('1. Assurez-vous d\'être sur une page d\'exercice');
  console.log('2. Vérifiez la structure HTML ci-dessus');
  console.log('3. Adaptez les sélecteurs CSS si nécessaire');
} else if (typeof isRunning !== 'undefined' && isRunning) {
  console.log('✅ L\'extension est en cours d\'exécution');
  console.log('   Vérifiez les logs: [Speexx AI]');
} else {
  console.log('✅ Tout semble OK !');
  console.log('   Cliquez sur le bouton "Démarrer" dans le popup de l\'extension');
  console.log('   Ou tapez: startAutomation()');
}
