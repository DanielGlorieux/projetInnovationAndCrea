document.addEventListener('DOMContentLoaded', function() {
  const startBtn = document.getElementById('startBtn');
  const stopBtn = document.getElementById('stopBtn');
  const status = document.getElementById('status');

  // Récupérer l'état actuel
  chrome.storage.local.get(['isRunning'], function(result) {
    updateStatus(result.isRunning || false);
  });

  startBtn.addEventListener('click', async function() {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    
    if (!tab.url.includes('portal.speexx.com')) {
      alert('Veuillez ouvrir une page Speexx avant de démarrer.');
      return;
    }

    chrome.storage.local.set({ isRunning: true });
    chrome.tabs.sendMessage(tab.id, { action: 'start' });
    updateStatus(true);
  });

  stopBtn.addEventListener('click', async function() {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    
    chrome.storage.local.set({ isRunning: false });
    chrome.tabs.sendMessage(tab.id, { action: 'stop' });
    updateStatus(false);
  });

  function updateStatus(isRunning) {
    if (isRunning) {
      status.textContent = '🔄 Automatisation en cours...';
      status.className = 'status-running';
      startBtn.disabled = true;
      stopBtn.disabled = false;
    } else {
      status.textContent = '✅ Prêt à démarrer';
      status.className = 'status-ready';
      startBtn.disabled = false;
      stopBtn.disabled = true;
    }
  }
});
