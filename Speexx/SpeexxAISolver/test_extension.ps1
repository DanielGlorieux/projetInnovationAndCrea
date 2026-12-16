# 🧪 Script de Test Rapide - Extension Speexx AI Solver v2.3.1

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   🔍 Test Extension Speexx AI Solver" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Test 1: Vérifier Ollama
Write-Host "📦 Test 1: Vérification Ollama..." -ForegroundColor Yellow
try {
    $ollamaList = ollama list 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Ollama est accessible" -ForegroundColor Green
        Write-Host "`nModèles disponibles:" -ForegroundColor White
        Write-Host $ollamaList -ForegroundColor Gray
        
        # Vérifier les modèles requis
        $hasLlama = $ollamaList -match "llama3\.2"
        $hasGemma = $ollamaList -match "gemma3"
        
        if ($hasLlama -or $hasGemma) {
            Write-Host "`n✅ Modèles compatibles trouvés!" -ForegroundColor Green
        } else {
            Write-Host "`n⚠️  Aucun modèle compatible (llama3.2 ou gemma3)" -ForegroundColor Yellow
            Write-Host "   Installez avec: ollama pull llama3.2" -ForegroundColor Gray
        }
    } else {
        throw "Ollama non accessible"
    }
} catch {
    Write-Host "❌ Erreur: $_" -ForegroundColor Red
    Write-Host "   Assurez-vous qu'Ollama est installé et démarré" -ForegroundColor Gray
}

# Test 2: Vérifier le port Ollama
Write-Host "`n📡 Test 2: Port Ollama (11434)..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -Method Get -TimeoutSec 5
    Write-Host "✅ API Ollama accessible sur port 11434" -ForegroundColor Green
} catch {
    Write-Host "❌ API Ollama non accessible" -ForegroundColor Red
    Write-Host "   Erreur: $_" -ForegroundColor Gray
}

# Test 3: Vérifier les fichiers de l'extension
Write-Host "`n📁 Test 3: Fichiers de l'extension..." -ForegroundColor Yellow
$extensionPath = "$PSScriptRoot"
$requiredFiles = @(
    "manifest.json",
    "content-ai.js",
    "popup-ai.js",
    "popup.html",
    "background.js"
)

$allFilesPresent = $true
foreach ($file in $requiredFiles) {
    $filePath = Join-Path $extensionPath $file
    if (Test-Path $filePath) {
        Write-Host "  ✅ $file" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $file MANQUANT!" -ForegroundColor Red
        $allFilesPresent = $false
    }
}

if ($allFilesPresent) {
    Write-Host "`n✅ Tous les fichiers sont présents" -ForegroundColor Green
} else {
    Write-Host "`n❌ Fichiers manquants détectés!" -ForegroundColor Red
}

# Test 4: Vérifier la version dans manifest.json
Write-Host "`n🔖 Test 4: Version de l'extension..." -ForegroundColor Yellow
$manifestPath = Join-Path $extensionPath "manifest.json"
if (Test-Path $manifestPath) {
    $manifest = Get-Content $manifestPath -Raw | ConvertFrom-Json
    $version = $manifest.version
    Write-Host "  Version actuelle: $version" -ForegroundColor Cyan
    
    if ($version -eq "2.3.1") {
        Write-Host "  ✅ Version correcte (2.3.1)" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  Version inattendue (attendu: 2.3.1)" -ForegroundColor Yellow
    }
} else {
    Write-Host "  ❌ manifest.json introuvable!" -ForegroundColor Red
}

# Résumé et instructions
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   📋 RÉSUMÉ DES TESTS" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "📝 Prochaines étapes:" -ForegroundColor White
Write-Host "  1. Ouvrir Edge et aller à: edge://extensions/" -ForegroundColor Gray
Write-Host "  2. Activer le 'Mode développeur'" -ForegroundColor Gray
Write-Host "  3. Cliquer sur 'Recharger' pour l'extension" -ForegroundColor Gray
Write-Host "  4. Ouvrir: https://portal.speexx.com/..." -ForegroundColor Gray
Write-Host "  5. Appuyer sur F5 pour recharger la page" -ForegroundColor Gray
Write-Host "  6. Ouvrir la console (F12) et vérifier:" -ForegroundColor Gray
Write-Host "     • Message: '✅ [Speexx AI] Content script chargé v2.3.1'" -ForegroundColor Gray
Write-Host "     • Taper: console.log(window.speexxDebug.version)" -ForegroundColor Gray

Write-Host "`n🧪 Tests additionnels:" -ForegroundColor White
Write-Host "  • Ouvrir TEST_EXTENSION.html dans Edge" -ForegroundColor Gray
Write-Host "  • Lire RELOAD_INSTRUCTIONS.md pour plus de détails" -ForegroundColor Gray
Write-Host "  • Lire FIX_SUMMARY.md pour comprendre les correctifs" -ForegroundColor Gray

Write-Host "`n🚀 Test rapide dans la console Speexx:" -ForegroundColor White
Write-Host @"
console.log('Extension:', typeof window.speexxDebug !== 'undefined' ? '✅' : '❌');
console.log('Version:', window.speexxDebug?.version);
"@ -ForegroundColor Cyan

Write-Host "`n========================================`n" -ForegroundColor Cyan

# Proposer d'ouvrir les fichiers
Write-Host "Voulez-vous ouvrir les fichiers de documentation? (O/N)" -ForegroundColor Yellow -NoNewline
$response = Read-Host " "
if ($response -eq "O" -or $response -eq "o") {
    $testHtml = Join-Path $extensionPath "TEST_EXTENSION.html"
    $reloadMd = Join-Path $extensionPath "RELOAD_INSTRUCTIONS.md"
    $fixSummary = Join-Path $extensionPath "FIX_SUMMARY.md"
    
    if (Test-Path $testHtml) {
        Write-Host "🌐 Ouverture de TEST_EXTENSION.html..." -ForegroundColor Green
        Start-Process $testHtml
    }
    
    if (Test-Path $reloadMd) {
        Write-Host "📄 Ouverture de RELOAD_INSTRUCTIONS.md..." -ForegroundColor Green
        Start-Process $reloadMd
    }
    
    if (Test-Path $fixSummary) {
        Write-Host "📄 Ouverture de FIX_SUMMARY.md..." -ForegroundColor Green
        Start-Process $fixSummary
    }
}

Write-Host "`n✅ Tests terminés!`n" -ForegroundColor Green
