@echo off
REM Script pour ouvrir les fichiers de test et documentation
echo.
echo ========================================
echo    Test Extension Speexx AI Solver
echo ========================================
echo.

echo Ouverture des fichiers...
echo.

REM Ouvrir la page de test HTML dans Edge
start msedge "%~dp0TEST_EXTENSION.html"
echo [OK] TEST_EXTENSION.html ouvert dans Edge

REM Attendre un peu
timeout /t 2 /nobreak >nul

REM Ouvrir les fichiers markdown
start "" "%~dp0START_HERE.md"
echo [OK] START_HERE.md ouvert

timeout /t 1 /nobreak >nul

start "" "%~dp0QUICKSTART.md"
echo [OK] QUICKSTART.md ouvert

echo.
echo ========================================
echo    Prochaines etapes:
echo ========================================
echo.
echo 1. Testez dans TEST_EXTENSION.html
echo 2. Lisez START_HERE.md pour le guide
echo 3. Rechargez l'extension dans Edge
echo 4. Allez sur Speexx et F5
echo 5. F12 pour verifier le chargement
echo.

pause
