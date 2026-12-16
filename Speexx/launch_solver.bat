@echo off
echo.
echo ============================================================
echo   SPEEXX SELENIUM SOLVER - Installation et Lancement
echo ============================================================
echo.

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installé ou n'est pas dans le PATH
    echo Installez Python depuis https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Python detecte : OK
echo.

REM Vérifier si Ollama est installé
ollama --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Ollama n'est pas installé
    echo Installez Ollama depuis https://ollama.ai/
    pause
    exit /b 1
)

echo [2/4] Ollama detecte : OK
echo.

REM Installer les dépendances Python
echo [3/4] Installation des dependances Python...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo [ERREUR] Echec de l'installation des dependances
    pause
    exit /b 1
)

echo [3/4] Dependances installees : OK
echo.

REM Vérifier si les modèles Ollama sont disponibles
echo [4/4] Verification des modeles Ollama...
ollama list
echo.

echo ============================================================
echo   Tout est pret ! Lancement du solver...
echo ============================================================
echo.

REM Lancer le script Python
python speexx_selenium_solver.py

pause
