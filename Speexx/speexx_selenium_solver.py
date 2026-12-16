# Speexx Selenium Solver avec Ollama LLM
# Ce script utilise l'IA locale pour analyser et résoudre les exercices Speexx

import json
import time
import subprocess
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class OllamaLLM:
    """Interface pour communiquer avec Ollama en local"""
    
    def __init__(self, model="llama3.2:latest"):
        self.model = model
        logger.info(f"Initialisation d'Ollama avec le modèle: {model}")
    
    def analyze_exercise(self, html_content, question_text=""):
        """
        Envoie le HTML à Ollama pour analyse
        """
        prompt = f"""Tu es un expert en analyse HTML d'exercices de langue.
Analyse ce contenu HTML d'un exercice Speexx et retourne UNIQUEMENT un objet JSON valide.

HTML de l'exercice:
{html_content[:3000]}

Question (si présente): {question_text}

Retourne un JSON avec cette structure exacte:
{{
    "exercise_type": "fill_blank|multiple_choice|single_choice|drag_drop|scrambled",
    "question": "la question posée",
    "blanks": [
        {{"id": "blank1", "position": 0, "answer": "réponse suggérée"}}
    ],
    "choices": [
        {{"text": "choix 1", "is_correct": true}},
        {{"text": "choix 2", "is_correct": false}}
    ],
    "draggable_items": ["item1", "item2"],
    "confidence": 0.85
}}

Réponds UNIQUEMENT avec le JSON, sans texte avant ou après."""

        try:
            # Appeler Ollama via subprocess
            result = subprocess.run(
                ['ollama', 'run', self.model],
                input=prompt,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            response = result.stdout.strip()
            logger.info(f"Réponse brute d'Ollama: {response[:200]}...")
            
            # Nettoyer la réponse pour extraire le JSON
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            
            if json_start != -1 and json_end > json_start:
                json_str = response[json_start:json_end]
                return json.loads(json_str)
            else:
                logger.error("Pas de JSON valide dans la réponse")
                return None
                
        except subprocess.TimeoutExpired:
            logger.error("Timeout lors de l'appel à Ollama")
            return None
        except json.JSONDecodeError as e:
            logger.error(f"Erreur de parsing JSON: {e}")
            logger.error(f"Contenu reçu: {response}")
            return None
        except Exception as e:
            logger.error(f"Erreur lors de l'appel à Ollama: {e}")
            return None


class SpeexxSeleniumSolver:
    """Résolveur d'exercices Speexx utilisant Selenium et Ollama"""
    
    def __init__(self, use_llm=True, model="llama3.2:latest"):
        self.driver = None
        self.wait = None
        self.llm = OllamaLLM(model) if use_llm else None
        logger.info("SpeexxSeleniumSolver initialisé")
    
    def start_browser(self):
        """Démarre le navigateur Edge avec Selenium"""
        logger.info("Démarrage du navigateur Edge...")
        
        options = webdriver.EdgeOptions()
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        self.driver = webdriver.Edge(options=options)
        self.wait = WebDriverWait(self.driver, 10)
        self.driver.maximize_window()
        
        logger.info("Navigateur démarré avec succès")
    
    def navigate_to_speexx(self, url="https://portal.speexx.com"):
        """Navigue vers Speexx"""
        logger.info(f"Navigation vers {url}")
        self.driver.get(url)
        time.sleep(2)
    
    def get_exercise_html(self):
        """Récupère le HTML de l'exercice actuel"""
        try:
            # Récupérer le container principal de l'exercice
            exercise_container = self.wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, "exercise-container"))
            )
            return exercise_container.get_attribute('outerHTML')
        except:
            # Fallback : récupérer tout le body
            return self.driver.find_element(By.TAG_NAME, 'body').get_attribute('innerHTML')
    
    def get_question_text(self):
        """Récupère le texte de la question"""
        try:
            selectors = [
                '.exercise-instruction',
                '.question-text',
                '.instruction',
                '[class*="instruction"]'
            ]
            
            for selector in selectors:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    text = element.text.strip()
                    if text:
                        return text
                except:
                    continue
            
            return ""
        except:
            return ""
    
    def solve_fill_blank_exercise(self, analysis):
        """Résout un exercice à trous"""
        logger.info("Résolution d'un exercice à trous...")
        
        try:
            # Trouver tous les champs de saisie
            blanks = self.driver.find_elements(By.CSS_SELECTOR, 
                'input[type="text"]:not([type="hidden"]), input.blank, input.gap')
            
            logger.info(f"Trouvé {len(blanks)} champs à remplir")
            
            # Si on a des réponses du LLM
            if analysis and 'blanks' in analysis:
                for i, blank_info in enumerate(analysis['blanks']):
                    if i < len(blanks):
                        answer = blank_info.get('answer', '')
                        if answer:
                            blanks[i].clear()
                            blanks[i].send_keys(answer)
                            logger.info(f"Rempli le champ {i+1} avec: {answer}")
                            time.sleep(0.3)
            else:
                # Fallback : essayer de cliquer sur le bouton Solution
                try:
                    solution_btn = self.driver.find_element(By.CSS_SELECTOR, 
                        'button.solution, .btn-solution, button:contains("Solution")')
                    solution_btn.click()
                    logger.info("Bouton Solution cliqué")
                    time.sleep(1)
                except:
                    logger.warning("Impossible de trouver le bouton Solution")
            
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la résolution à trous: {e}")
            return False
    
    def solve_multiple_choice_exercise(self, analysis):
        """Résout un exercice à choix multiples"""
        logger.info("Résolution d'un exercice à choix multiples...")
        
        try:
            checkboxes = self.driver.find_elements(By.CSS_SELECTOR, 
                'input[type="checkbox"]')
            
            logger.info(f"Trouvé {len(checkboxes)} cases à cocher")
            
            if analysis and 'choices' in analysis:
                # Utiliser l'analyse du LLM
                labels = self.driver.find_elements(By.CSS_SELECTOR, 
                    'label, .answer-text, .choice-text')
                
                for choice in analysis['choices']:
                    if choice.get('is_correct', False):
                        choice_text = choice.get('text', '').lower()
                        
                        # Trouver le label correspondant
                        for i, label in enumerate(labels):
                            if choice_text in label.text.lower() and i < len(checkboxes):
                                if not checkboxes[i].is_selected():
                                    checkboxes[i].click()
                                    logger.info(f"Coché: {choice_text}")
                                    time.sleep(0.2)
                                break
            else:
                # Fallback : cocher les 2 premières options
                for i, checkbox in enumerate(checkboxes[:2]):
                    if not checkbox.is_selected():
                        checkbox.click()
                        logger.info(f"Coché l'option {i+1}")
                        time.sleep(0.2)
            
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la résolution choix multiples: {e}")
            return False
    
    def solve_single_choice_exercise(self, analysis):
        """Résout un exercice à choix unique"""
        logger.info("Résolution d'un exercice à choix unique...")
        
        try:
            radios = self.driver.find_elements(By.CSS_SELECTOR, 
                'input[type="radio"]')
            
            logger.info(f"Trouvé {len(radios)} boutons radio")
            
            if analysis and 'choices' in analysis:
                # Utiliser l'analyse du LLM
                labels = self.driver.find_elements(By.CSS_SELECTOR, 
                    'label, .answer-text, .choice-text')
                
                for choice in analysis['choices']:
                    if choice.get('is_correct', False):
                        choice_text = choice.get('text', '').lower()
                        
                        for i, label in enumerate(labels):
                            if choice_text in label.text.lower() and i < len(radios):
                                radios[i].click()
                                logger.info(f"Sélectionné: {choice_text}")
                                return True
            
            # Fallback : sélectionner la première option
            if radios:
                radios[0].click()
                logger.info("Sélectionné la première option")
            
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la résolution choix unique: {e}")
            return False
    
    def solve_drag_drop_exercise(self, analysis):
        """Résout un exercice de drag & drop"""
        logger.info("Résolution d'un exercice drag & drop...")
        
        try:
            draggables = self.driver.find_elements(By.CSS_SELECTOR, 
                '[draggable="true"], .draggable, .drag-item')
            droppables = self.driver.find_elements(By.CSS_SELECTOR, 
                '.droppable, .drop-zone, .drop-target')
            
            logger.info(f"Trouvé {len(draggables)} éléments déplaçables et {len(droppables)} zones de dépôt")
            
            # Créer une instance d'ActionChains
            actions = ActionChains(self.driver)
            
            # Associer chaque draggable à un droppable
            for i, draggable in enumerate(draggables):
                if i < len(droppables):
                    try:
                        # Effectuer le drag & drop
                        actions.drag_and_drop(draggable, droppables[i]).perform()
                        logger.info(f"Déplacé l'élément {i+1}")
                        time.sleep(0.5)
                    except Exception as e:
                        logger.warning(f"Échec du drag & drop pour l'élément {i+1}: {e}")
            
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la résolution drag & drop: {e}")
            return False
    
    def detect_exercise_type(self):
        """Détecte automatiquement le type d'exercice"""
        try:
            # Vérifier les checkboxes
            if self.driver.find_elements(By.CSS_SELECTOR, 'input[type="checkbox"]'):
                return 'multiple_choice'
            
            # Vérifier les radios
            if self.driver.find_elements(By.CSS_SELECTOR, 'input[type="radio"]'):
                return 'single_choice'
            
            # Vérifier les champs de texte
            if self.driver.find_elements(By.CSS_SELECTOR, 
                'input[type="text"]:not([type="hidden"]), input.blank'):
                return 'fill_blank'
            
            # Vérifier le drag & drop
            if self.driver.find_elements(By.CSS_SELECTOR, '[draggable="true"], .draggable'):
                return 'drag_drop'
            
            return 'unknown'
            
        except:
            return 'unknown'
    
    def solve_current_exercise(self):
        """Résout l'exercice actuellement affiché"""
        try:
            logger.info("="*60)
            logger.info("Début de la résolution de l'exercice")
            
            # Attendre que la page soit chargée
            time.sleep(2)
            
            # Détecter le type d'exercice
            exercise_type = self.detect_exercise_type()
            logger.info(f"Type d'exercice détecté: {exercise_type}")
            
            # Récupérer le HTML et la question si on utilise le LLM
            analysis = None
            if self.llm:
                html_content = self.get_exercise_html()
                question_text = self.get_question_text()
                logger.info(f"Question: {question_text[:100]}...")
                
                logger.info("Envoi à Ollama pour analyse...")
                analysis = self.llm.analyze_exercise(html_content, question_text)
                
                if analysis:
                    logger.info(f"Analyse reçue: {json.dumps(analysis, indent=2, ensure_ascii=False)}")
                    exercise_type = analysis.get('exercise_type', exercise_type)
            
            # Résoudre selon le type
            success = False
            if exercise_type == 'fill_blank':
                success = self.solve_fill_blank_exercise(analysis)
            elif exercise_type == 'multiple_choice':
                success = self.solve_multiple_choice_exercise(analysis)
            elif exercise_type == 'single_choice':
                success = self.solve_single_choice_exercise(analysis)
            elif exercise_type == 'drag_drop':
                success = self.solve_drag_drop_exercise(analysis)
            else:
                logger.warning(f"Type d'exercice non supporté: {exercise_type}")
            
            if success:
                logger.info("✅ Exercice résolu avec succès")
            
            return success
            
        except Exception as e:
            logger.error(f"Erreur lors de la résolution: {e}")
            return False
    
    def click_correction(self):
        """Clique sur le bouton de correction"""
        try:
            selectors = [
                'button.correct',
                '.btn-correction',
                'button:contains("Correction")',
                'button:contains("Check")'
            ]
            
            for selector in selectors:
                try:
                    button = self.driver.find_element(By.CSS_SELECTOR, selector)
                    button.click()
                    logger.info("✅ Bouton 'Correction' cliqué")
                    time.sleep(2)
                    return True
                except:
                    continue
            
            logger.warning("Bouton Correction non trouvé")
            return False
            
        except Exception as e:
            logger.error(f"Erreur lors du clic sur Correction: {e}")
            return False
    
    def click_next(self):
        """Clique sur le bouton suivant"""
        try:
            selectors = [
                'button.next',
                'button.nxt-exercise',
                '.btn-next',
                'button:contains("Next")',
                'button:contains("Suivant")'
            ]
            
            for selector in selectors:
                try:
                    button = self.driver.find_element(By.CSS_SELECTOR, selector)
                    button.click()
                    logger.info("➡️ Bouton 'Next' cliqué")
                    time.sleep(2)
                    return True
                except:
                    continue
            
            logger.warning("Bouton Next non trouvé")
            return False
            
        except Exception as e:
            logger.error(f"Erreur lors du clic sur Next: {e}")
            return False
    
    def run_automation(self, max_exercises=10):
        """Lance l'automatisation complète"""
        logger.info(f"Démarrage de l'automatisation (max {max_exercises} exercices)")
        
        try:
            for i in range(max_exercises):
                logger.info(f"\n{'='*60}")
                logger.info(f"EXERCICE {i+1}/{max_exercises}")
                logger.info(f"{'='*60}\n")
                
                # Résoudre l'exercice
                if not self.solve_current_exercise():
                    logger.warning("Échec de la résolution, passage au suivant...")
                
                time.sleep(1)
                
                # Cliquer sur Correction
                self.click_correction()
                time.sleep(2)
                
                # Cliquer sur Next
                if not self.click_next():
                    logger.info("Plus d'exercices suivants ou bouton Next non trouvé")
                    break
                
                time.sleep(3)
            
            logger.info(f"\n{'='*60}")
            logger.info(f"Automatisation terminée : {i+1} exercices traités")
            logger.info(f"{'='*60}\n")
            
        except KeyboardInterrupt:
            logger.info("\n⚠️ Arrêt manuel de l'automatisation")
        except Exception as e:
            logger.error(f"Erreur durant l'automatisation: {e}")
    
    def quit(self):
        """Ferme le navigateur"""
        if self.driver:
            logger.info("Fermeture du navigateur...")
            self.driver.quit()


def main():
    """Fonction principale"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║      🎓 SPEEXX SELENIUM SOLVER avec Ollama LLM              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # Choisir le modèle
    print("Modèles Ollama disponibles:")
    print("  1. llama3.2:latest (2.0 GB) - Rapide")
    print("  2. gemma3:4b (3.3 GB) - Plus précis")
    print()
    
    choice = input("Choisir le modèle (1 ou 2) [défaut: 1]: ").strip()
    model = "gemma3:4b" if choice == "2" else "llama3.2:latest"
    
    use_llm_input = input("Utiliser le LLM pour l'analyse ? (o/n) [défaut: o]: ").strip().lower()
    use_llm = use_llm_input != 'n'
    
    solver = SpeexxSeleniumSolver(use_llm=use_llm, model=model)
    
    try:
        # Démarrer le navigateur
        solver.start_browser()
        
        # Naviguer vers Speexx
        solver.navigate_to_speexx()
        
        print("\n" + "="*60)
        print("⚠️  INSTRUCTIONS:")
        print("  1. Connectez-vous manuellement à votre compte Speexx")
        print("  2. Naviguez vers un exercice")
        print("  3. Appuyez sur ENTRÉE pour démarrer l'automatisation")
        print("="*60 + "\n")
        
        input("Appuyez sur ENTRÉE quand vous êtes prêt...")
        
        # Lancer l'automatisation
        max_ex = input("Nombre max d'exercices à traiter [défaut: 10]: ").strip()
        max_exercises = int(max_ex) if max_ex.isdigit() else 10
        
        solver.run_automation(max_exercises=max_exercises)
        
    except Exception as e:
        logger.error(f"Erreur fatale: {e}")
    finally:
        input("\nAppuyez sur ENTRÉE pour fermer le navigateur...")
        solver.quit()


if __name__ == "__main__":
    main()
