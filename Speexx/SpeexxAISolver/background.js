// Background Service Worker pour Speexx AI Solver

// Gestion des messages
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'analyzeWithOllama') {
    analyzeWithOllama(request.html, request.question, request.model)
      .then(result => sendResponse({ success: true, data: result }))
      .catch(error => sendResponse({ success: false, error: error.message }));
    return true; // Indique une réponse asynchrone
  }
});

// Fonction pour appeler Ollama
async function analyzeWithOllama(htmlContent, questionText, model = 'llama3.2:latest') {
  const prompt = `You are an expert at analyzing English language learning exercises from the Speexx platform.

EXERCISE HTML (excerpt):
${htmlContent.substring(0, 3000)}

QUESTION/INSTRUCTION:
${questionText}

TASK: Analyze this exercise and return ONLY a valid JSON object (no markdown, no explanations).

JSON STRUCTURE:
{
    "exercise_type": "fill_blank|multiple_choice|single_choice|drag_drop|scrambled",
    "blanks": [
        {"position": 0, "answer": "suggested answer"}
    ],
    "choices": [
        {"text": "choice text", "is_correct": true}
    ],
    "confidence": 0.85
}

IMPORTANT RULES:
1. For fill_blank exercises: Analyze the context and provide grammatically correct answers
2. Look for patterns like "have/has been" for present perfect continuous
3. Consider verb forms, prepositions, and common collocations
4. Return ONLY the JSON - no text before or after
5. Use only lowercase for answers unless proper nouns

RESPOND NOW WITH ONLY THE JSON:`;

  try {
    console.log('📤 Envoi à Ollama...');
    
    const response = await fetch('http://localhost:11434/api/generate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        model: model,
        prompt: prompt,
        stream: false,
        options: {
          temperature: 0.2,  // Moins créatif, plus déterministe
          top_p: 0.9,
          num_predict: 500   // Limite la longueur de la réponse
        }
      })
    });

    if (!response.ok) {
      throw new Error(`Ollama API error: ${response.status}`);
    }

    const data = await response.json();
    console.log('📥 Réponse Ollama brute:', data.response.substring(0, 200));

    // Nettoyer et parser la réponse
    let jsonText = data.response.trim();
    
    // Enlever les backticks markdown si présents
    jsonText = jsonText.replace(/```json\s*/g, '').replace(/```\s*/g, '');
    
    // Trouver le JSON dans la réponse
    const jsonStart = jsonText.indexOf('{');
    const jsonEnd = jsonText.lastIndexOf('}') + 1;
    
    if (jsonStart !== -1 && jsonEnd > jsonStart) {
      jsonText = jsonText.substring(jsonStart, jsonEnd);
      
      try {
        const analysis = JSON.parse(jsonText);
        console.log('✅ Analyse parsée:', analysis);
        return analysis;
      } catch (parseError) {
        console.error('❌ Erreur de parsing JSON:', parseError);
        console.error('Texte reçu:', jsonText);
        return null;
      }
    } else {
      console.error('❌ Pas de JSON valide trouvé dans la réponse');
      return null;
    }

  } catch (error) {
    console.error('❌ Erreur Ollama:', error);
    throw error;
  }
}

// Log au démarrage
console.log('🤖 Speexx AI Solver - Background Service Worker chargé');
