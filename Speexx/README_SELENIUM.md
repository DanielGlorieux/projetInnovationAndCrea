# 🚀 Speexx Selenium Solver avec Ollama LLM

## 🎯 Solution intelligente utilisant l'IA locale

Ce solver utilise **Ollama** (LLM local) pour analyser les exercices Speexx et **Selenium** pour les résoudre automatiquement.

## ✨ Avantages par rapport à l'extension

- ✅ **Analyse intelligente** : Le LLM comprend vraiment l'exercice
- ✅ **Plus précis** : Sélectionne les bonnes réponses au lieu d'essayer au hasard
- ✅ **Logs détaillés** : Vous voyez exactement ce qui se passe
- ✅ **Flexible** : Fonctionne avec n'importe quel type d'exercice
- ✅ **100% local** : Aucune donnée envoyée sur internet

## 📋 Prérequis

### 1. Python (3.8 ou supérieur)
Télécharger : https://www.python.org/downloads/

### 2. Ollama avec un modèle
Vous avez déjà :
- ✅ `llama3.2:latest` (2.0 GB) - Rapide
- ✅ `gemma3:4b` (3.3 GB) - Plus précis

### 3. Microsoft Edge
(déjà installé sur Windows)

## 🚀 Installation rapide

### Méthode 1 : Automatique (Recommandé)

Double-cliquez sur : **`launch_solver.bat`**

C'est tout ! Le script va :
1. Vérifier que Python et Ollama sont installés
2. Installer les dépendances (Selenium)
3. Lancer le solver

### Méthode 2 : Manuel

```bash
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. Lancer le solver
python speexx_selenium_solver.py
```

## 📖 Utilisation

1. **Lancer le script** (double-clic sur `launch_solver.bat`)

2. **Choisir le modèle LLM** :
   ```
   Modèles Ollama disponibles:
     1. llama3.2:latest (2.0 GB) - Rapide
     2. gemma3:4b (3.3 GB) - Plus précis
   
   Choisir le modèle (1 ou 2) [défaut: 1]: 2
   ```

3. **Se connecter à Speexx** :
   - Le navigateur Edge s'ouvre automatiquement
   - Connectez-vous à votre compte Speexx
   - Naviguez vers un exercice
   - Revenez au terminal et appuyez sur ENTRÉE

4. **Observer l'automatisation** :
   ```
   ============================================================
   EXERCICE 1/10
   ============================================================
   
   Type d'exercice détecté: fill_blank
   Envoi à Ollama pour analyse...
   Analyse reçue: {
     "exercise_type": "fill_blank",
     "blanks": [
       {"id": "blank1", "answer": "have been working"}
     ],
     "confidence": 0.92
   }
   ✅ Exercice résolu avec succès
   ✅ Bouton 'Correction' cliqué
   ➡️ Bouton 'Next' cliqué
   ```

5. **Le solver va** :
   - Analyser l'exercice avec l'IA
   - Remplir les champs / sélectionner les réponses
   - Cliquer sur "Correction"
   - Passer à l'exercice suivant
   - Répéter jusqu'à la fin

## 🎮 Options

### Avec LLM (Recommandé)
```
Utiliser le LLM pour l'analyse ? (o/n) [défaut: o]: o
```
Le LLM analysera chaque exercice pour trouver les bonnes réponses.

### Sans LLM (Fallback)
```
Utiliser le LLM pour l'analyse ? (o/n) [défaut: o]: n
```
Utilise des stratégies basiques (cliquer sur le bouton Solution, sélectionner les premières options, etc.)

### Nombre d'exercices
```
Nombre max d'exercices à traiter [défaut: 10]: 20
```
Définit combien d'exercices traiter avant de s'arrêter.

## 🔍 Comment ça marche ?

### 1. Détection automatique
Le script détecte le type d'exercice en analysant le HTML :
- Checkboxes → Choix multiples
- Radio buttons → Choix unique
- Input text → Texte à trous
- Draggable elements → Drag & Drop

### 2. Analyse par l'IA (Ollama)
```python
# Le HTML de l'exercice est envoyé à Ollama
prompt = """
Analyse ce contenu HTML d'un exercice Speexx...
Retourne un JSON avec les réponses suggérées
"""

# Ollama retourne :
{
  "exercise_type": "fill_blank",
  "blanks": [
    {"id": "blank1", "answer": "have been working"},
    {"id": "blank2", "answer": "since"}
  ],
  "confidence": 0.92
}
```

### 3. Résolution avec Selenium
Le script utilise Selenium pour :
- Remplir les champs de texte
- Cocher les cases
- Cliquer sur les boutons radio
- Effectuer des drag & drop
- Cliquer sur Correction et Next

### 4. Navigation automatique
Passe automatiquement d'un exercice à l'autre jusqu'à la fin.

## 📊 Exemple de logs

```
============================================================
EXERCICE 1/10
============================================================

Début de la résolution de l'exercice
Type d'exercice détecté: fill_blank
Question: Complete the sentences with the correct form...
Envoi à Ollama pour analyse...
Réponse brute d'Ollama: {"exercise_type":"fill_blank",...
Analyse reçue: {
  "exercise_type": "fill_blank",
  "question": "Complete the sentences...",
  "blanks": [
    {
      "id": "blank1",
      "position": 0,
      "answer": "have been working"
    },
    {
      "id": "blank2",
      "position": 1,
      "answer": "since"
    }
  ],
  "confidence": 0.92
}
Résolution d'un exercice à trous...
Trouvé 2 champs à remplir
Rempli le champ 1 avec: have been working
Rempli le champ 2 avec: since
✅ Exercice résolu avec succès
✅ Bouton 'Correction' cliqué
➡️ Bouton 'Next' cliqué

============================================================
EXERCICE 2/10
============================================================
...
```

## 🐛 Dépannage

### Erreur : "Python n'est pas installé"
→ Installez Python depuis https://www.python.org/downloads/
→ Cochez "Add Python to PATH" pendant l'installation

### Erreur : "Ollama n'est pas installé"
→ Vous avez déjà Ollama, vérifiez qu'il est dans le PATH
→ Ouvrez un nouveau terminal et tapez `ollama list`

### Erreur : "Module selenium not found"
→ Installez avec : `pip install selenium`

### Le navigateur ne s'ouvre pas
→ Vérifiez que Microsoft Edge est installé
→ Essayez : `pip install --upgrade selenium`

### Ollama ne répond pas
→ Vérifiez qu'Ollama est en cours d'exécution
→ Testez avec : `ollama run llama3.2:latest "hello"`

### Le LLM ne trouve pas les bonnes réponses
→ Essayez le modèle `gemma3:4b` (plus précis)
→ Le LLM fait de son mieux, mais peut se tromper parfois

### Les exercices ne sont pas résolus
→ Regardez les logs pour voir ce qui est détecté
→ Certains types d'exercices peuvent nécessiter des ajustements

## ⚙️ Configuration avancée

### Changer le timeout
Dans `speexx_selenium_solver.py`, ligne 96 :
```python
self.wait = WebDriverWait(self.driver, 10)  # 10 secondes
```

### Modifier les délais
```python
time.sleep(2)  # Ajustez selon votre connexion
```

### Ajouter de nouveaux sélecteurs
```python
selectors = [
    'button.correct',
    '.btn-correction',
    'button:contains("Correction")',
    # Ajoutez vos sélecteurs ici
]
```

## 📈 Performances

### Avec Ollama LLM
- ⏱️ ~5-10 secondes par exercice
- 🎯 Précision : 70-85% selon le type d'exercice
- 💾 RAM utilisée : ~4-6 GB (pour le modèle)

### Sans LLM (Fallback)
- ⏱️ ~2-3 secondes par exercice
- 🎯 Précision : 30-50% (stratégies basiques)
- 💾 RAM utilisée : ~500 MB

## 🆚 Extension vs Selenium Solver

| Fonctionnalité | Extension | Selenium Solver |
|----------------|-----------|-----------------|
| Installation | Facile | Moyenne |
| Précision | Basique | Élevée (avec LLM) |
| Contrôle | Limité | Total |
| Logs | Console | Terminal détaillé |
| Debugging | Difficile | Facile |
| Personnalisation | Limitée | Totale |
| IA locale | ❌ | ✅ |

## 📝 Notes importantes

- Le LLM fait de son mieux pour comprendre les exercices, mais peut se tromper
- Les exercices complexes peuvent nécessiter des ajustements du code
- Utilisez de manière responsable et conforme aux règles de votre établissement
- Les logs montrent exactement ce qui se passe à chaque étape

## 🤝 Contribution

Pour améliorer le solver :
1. Regardez les logs pour identifier les problèmes
2. Ajustez les sélecteurs CSS si nécessaire
3. Modifiez le prompt Ollama pour de meilleures analyses
4. Testez sur différents types d'exercices

## 📄 Licence

Ce projet est fourni "tel quel" à des fins éducatives.

---

**🎉 Bon apprentissage automatisé avec Speexx Selenium Solver !**

Version 2.0.0 - Propulsé par Ollama LLM
