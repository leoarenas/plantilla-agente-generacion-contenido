$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $repoRoot

Write-Host "Verificando Python..."
$pythonVersion = & python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "Python no esta instalado o no esta en PATH."
}

Write-Host $pythonVersion
Write-Host "Preparando runtime local..."
& python .\skills\content-engine\scripts\bootstrap_content_engine.py --workspace .
if ($LASTEXITCODE -ne 0) {
    throw "Fallo la preparacion del runtime."
}

Write-Host "Verificando estructura final..."
& python .\scripts\verify_template.py --workspace .
if ($LASTEXITCODE -ne 0) {
    throw "La verificacion final fallo."
}

Write-Host ""
Write-Host "Plantilla lista."
Write-Host "Siguiente paso: editar content-engine-runtime\briefs\brand-brief.yaml y content-engine-runtime\config\.env"
