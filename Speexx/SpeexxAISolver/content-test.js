// TEST MINIMAL - Vérifier si le content script se charge
console.log('🧪 TEST: Content script minimaliste chargé !');

// Créer une notification visuelle
const testDiv = document.createElement('div');
testDiv.id = 'speexx-test';
testDiv.style.cssText = `
  position: fixed;
  top: 10px;
  right: 10px;
  background: #4CAF50;
  color: white;
  padding: 15px 20px;
  border-radius: 5px;
  z-index: 999999;
  font-family: Arial, sans-serif;
  font-size: 14px;
  box-shadow: 0 4px 8px rgba(0,0,0,0.3);
`;
testDiv.textContent = '✅ Extension Speexx AI TEST chargée !';
document.body.appendChild(testDiv);

// Retirer après 5 secondes
setTimeout(() => {
  testDiv.remove();
}, 5000);

// Fonction de test simple
function testFunction() {
  console.log('✅ testFunction() appelée avec succès');
  alert('✅ L\'extension fonctionne !');
}

// Exposer globalement pour les tests
window.speexxTest = {
  loaded: true,
  version: '2.3.0-test',
  test: testFunction
};

console.log('✅ window.speexxTest créé:', window.speexxTest);
