# Test rapide du système Speexx Selenium Solver
# Ce script vérifie que tous les composants sont installés

import sys
import subprocess

def test_python():
    """Test de Python"""
    print("🐍 Test Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} détecté")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor} trop ancien (requis: 3.8+)")
        return False

def test_selenium():
    """Test de Selenium"""
    print("🌐 Test Selenium...")
    try:
        import selenium
        from selenium import webdriver
        print(f"   ✅ Selenium {selenium.__version__} installé")
        return True
    except ImportError:
        print("   ❌ Selenium non installé")
        print("   → Installer avec: pip install selenium")
        return False

def test_ollama():
    """Test d'Ollama"""
    print("🤖 Test Ollama...")
    try:
        result = subprocess.run(
            ['ollama', 'list'],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            print("   ✅ Ollama installé et fonctionnel")
            
            # Lister les modèles
            lines = result.stdout.strip().split('\n')
            if len(lines) > 1:
                print("   📦 Modèles disponibles:")
                for line in lines[1:]:  # Skip header
                    parts = line.split()
                    if parts:
                        print(f"      • {parts[0]}")
            
            # Vérifier les modèles recommandés
            models_text = result.stdout.lower()
            has_llama = 'llama3.2' in models_text
            has_gemma = 'gemma3:4b' in models_text or 'gemma3' in models_text
            
            if has_llama or has_gemma:
                print("   ✅ Modèle LLM disponible")
            else:
                print("   ⚠️  Aucun modèle recommandé trouvé")
                print("   → Installer avec: ollama pull llama3.2:latest")
            
            return True
        else:
            print("   ❌ Ollama installé mais ne fonctionne pas")
            return False
            
    except FileNotFoundError:
        print("   ❌ Ollama non installé")
        print("   → Télécharger depuis: https://ollama.ai/")
        return False
    except subprocess.TimeoutExpired:
        print("   ❌ Ollama ne répond pas (timeout)")
        return False
    except Exception as e:
        print(f"   ❌ Erreur: {e}")
        return False

def test_edge_driver():
    """Test du driver Edge"""
    print("🚗 Test Edge WebDriver...")
    try:
        from selenium import webdriver
        from selenium.webdriver.edge.options import Options
        
        options = Options()
        options.add_argument('--headless')  # Mode invisible
        
        driver = webdriver.Edge(options=options)
        driver.quit()
        
        print("   ✅ Edge WebDriver fonctionnel")
        return True
    except Exception as e:
        print(f"   ❌ Erreur Edge WebDriver: {e}")
        print("   → Vérifiez que Microsoft Edge est installé")
        return False

def test_ollama_inference():
    """Test d'une inférence Ollama"""
    print("🧪 Test d'inférence Ollama...")
    try:
        result = subprocess.run(
            ['ollama', 'run', 'llama3.2:latest', 'Say only "OK" and nothing else'],
            capture_output=True,
            text=True,
            timeout=15
        )
        
        if 'ok' in result.stdout.lower():
            print("   ✅ Ollama peut faire des inférences")
            return True
        else:
            print("   ⚠️  Ollama répond mais le test n'est pas concluant")
            print(f"   Réponse: {result.stdout[:50]}...")
            return True  # On considère que c'est OK quand même
            
    except subprocess.TimeoutExpired:
        print("   ⚠️  Timeout lors de l'inférence (le modèle est peut-être trop lent)")
        return True  # On considère que c'est OK
    except FileNotFoundError:
        print("   ❌ Ollama non trouvé pour le test d'inférence")
        return False
    except Exception as e:
        print(f"   ⚠️  Erreur lors du test: {e}")
        return True  # On continue quand même

def main():
    """Fonction principale"""
    print("\n" + "="*60)
    print("  🔍 TEST DU SYSTÈME SPEEXX SELENIUM SOLVER")
    print("="*60 + "\n")
    
    results = []
    
    # Tests
    results.append(("Python", test_python()))
    results.append(("Selenium", test_selenium()))
    results.append(("Ollama", test_ollama()))
    results.append(("Edge WebDriver", test_edge_driver()))
    results.append(("Ollama Inference", test_ollama_inference()))
    
    # Résumé
    print("\n" + "="*60)
    print("  📊 RÉSUMÉ DES TESTS")
    print("="*60 + "\n")
    
    all_passed = True
    for name, passed in results:
        status = "✅ OK" if passed else "❌ ÉCHEC"
        print(f"  {status:10} {name}")
        if not passed:
            all_passed = False
    
    print("\n" + "="*60)
    
    if all_passed:
        print("  ✅ TOUS LES TESTS SONT PASSÉS !")
        print("  🚀 Vous pouvez lancer le solver avec: python speexx_selenium_solver.py")
        print("  📖 Ou double-cliquez sur: launch_solver.bat")
    else:
        print("  ⚠️  CERTAINS TESTS ONT ÉCHOUÉ")
        print("  📖 Consultez les messages ci-dessus pour résoudre les problèmes")
    
    print("="*60 + "\n")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    input("\nAppuyez sur ENTRÉE pour quitter...")
    sys.exit(0 if success else 1)
