// Popup AI - Interface utilisateur pour Speexx AI Solver

const modelSelect = document.getElementById('modelSelect');
const startBtn = document.getElementById('startBtn');
const stopBtn = document.getElementById('stopBtn');
const testBtn = document.getElementById('testBtn');
const ollamaStatus = document.getElementById('ollamaStatus');
const pageStatus = document.getElementById('pageStatus');
const exerciseCount = document.getElementById('exerciseCount');
const successRate = document.getElementById('successRate');
const logContainer = document.getElementById('logContainer');
const logSection = document.getElementById('logSection');

let stats = { total: 0, success: 0 };

// Charger les stats et l'état
chrome.storage.local.get(['isRunning', 'selectedModel', 'stats'], function(result) {
  if (result.selectedModel) {
    modelSelect.value = result.selectedModel;
  }
  if (result.stats) {
    stats = result.stats;
    updateStats();
  }
  updateUI(result.isRunning || false);
});

// Vérifier le statut initial
checkStatus();

// Test d'Ollama
testBtn.addEventListener('click', async function() {
  testBtn.disabled = true;
  testBtn.innerHTML = '<span class="loading"></span>Test en cours...';
  
  const isOk = await testOllama();
  
  if (isOk) {
    ollamaStatus.className = 'status-icon status-ok';
    ollamaStatus.textContent = '✓';
    startBtn.disabled = false;
    addLog('✅ Ollama opérationnel');
  } else {
    ollamaStatus.className = 'status-icon status-error';
    ollamaStatus.textContent = '✗';
    startBtn.disabled = true;
    addLog('❌ Ollama non accessible');
    alert('Ollama n\'est pas accessible.\n\nAssurez-vous que :\n1. Ollama est installé\n2. Le service Ollama est en cours d\'exécution\n3. Le modèle sélectionné est disponible');
  }
  
  testBtn.disabled = false;
  testBtn.innerHTML = '🔍 Tester Ollama';
});

// Démarrer l'automatisation
startBtn.addEventListener('click', async function() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  
  if (!tab.url.includes('portal.speexx.com')) {
    alert('Veuillez ouvrir une page Speexx avant de démarrer.');
    return;
  }

  const selectedModel = modelSelect.value;
  chrome.storage.local.set({ 
    isRunning: true, 
    selectedModel: selectedModel 
  });
  
  try {
    const response = await chrome.tabs.sendMessage(tab.id, { 
      action: 'start',
      model: selectedModel
    });
    
    if (response && response.success) {
      updateUI(true);
      addLog(`🚀 Démarrage avec ${selectedModel}`);
    } else {
      addLog('⚠️ Le content script n\'a pas répondu');
      // Réinjecter le content script si nécessaire
      await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        files: ['content-ai.js']
      });
      addLog('🔄 Content script réinjecté, réessayez');
      chrome.storage.local.set({ isRunning: false });
    }
  } catch (error) {
    console.error('Erreur lors de l\'envoi du message:', error);
    addLog('❌ Erreur: ' + error.message);
    
    // Réinjecter le content script
    try {
      await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        files: ['content-ai.js']
      });
      addLog('🔄 Content script injecté, cliquez à nouveau sur Démarrer');
    } catch (injectError) {
      addLog('❌ Impossible d\'injecter le script: ' + injectError.message);
    }
    
    chrome.storage.local.set({ isRunning: false });
  }
});

// Arrêter l'automatisation
stopBtn.addEventListener('click', async function() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  
  chrome.storage.local.set({ isRunning: false });
  chrome.tabs.sendMessage(tab.id, { action: 'stop' });
  
  updateUI(false);
  addLog('⏹️ Arrêt de l\'automatisation');
});

// Tester la connexion à Ollama
async function testOllama() {
  try {
    const response = await fetch('http://localhost:11434/api/tags', {
      method: 'GET'
    });
    
    if (response.ok) {
      const data = await response.json();
      console.log('Modèles Ollama disponibles:', data);
      return true;
    }
    return false;
  } catch (error) {
    console.error('Erreur test Ollama:', error);
    return false;
  }
}

// Vérifier les statuts
async function checkStatus() {
  // Vérifier Ollama
  const ollamaOk = await testOllama();
  if (ollamaOk) {
    ollamaStatus.className = 'status-icon status-ok';
    ollamaStatus.textContent = '✓';
    startBtn.disabled = false;
  } else {
    ollamaStatus.className = 'status-icon status-error';
    ollamaStatus.textContent = '✗';
    startBtn.disabled = true;
  }

  // Vérifier la page
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab && tab.url && tab.url.includes('portal.speexx.com')) {
    pageStatus.className = 'status-icon status-ok';
    pageStatus.textContent = '✓';
  } else {
    pageStatus.className = 'status-icon status-error';
    pageStatus.textContent = '✗';
  }
}

// Mettre à jour l'interface
function updateUI(isRunning) {
  if (isRunning) {
    startBtn.style.display = 'none';
    stopBtn.style.display = 'block';
    testBtn.disabled = true;
    modelSelect.disabled = true;
    logSection.style.display = 'block';
  } else {
    startBtn.style.display = 'block';
    stopBtn.style.display = 'none';
    testBtn.disabled = false;
    modelSelect.disabled = false;
  }
}

// Ajouter un log
function addLog(message) {
  const entry = document.createElement('div');
  entry.className = 'log-entry';
  const time = new Date().toLocaleTimeString();
  entry.textContent = `[${time}] ${message}`;
  logContainer.insertBefore(entry, logContainer.firstChild);
  
  // Garder seulement les 50 derniers logs
  while (logContainer.children.length > 50) {
    logContainer.removeChild(logContainer.lastChild);
  }
}

// Mettre à jour les statistiques
function updateStats() {
  exerciseCount.textContent = stats.total;
  if (stats.total > 0) {
    const rate = Math.round((stats.success / stats.total) * 100);
    successRate.textContent = rate + '%';
  } else {
    successRate.textContent = '0%';
  }
}

// Écouter les messages du content script
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'log') {
    addLog(request.message);
  } else if (request.action === 'stats') {
    stats = request.stats;
    chrome.storage.local.set({ stats: stats });
    updateStats();
  }
});

// Rafraîchir les statuts toutes les 5 secondes
setInterval(checkStatus, 5000);
