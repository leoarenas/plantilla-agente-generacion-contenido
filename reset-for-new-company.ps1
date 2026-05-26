$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $repoRoot

$runsPath = Join-Path $repoRoot "content-engine-runtime\runs"
$briefTemplate = Join-Path $repoRoot "skills\content-engine\assets\templates\brand-brief.yaml"
$briefTarget = Join-Path $repoRoot "content-engine-runtime\briefs\brand-brief.yaml"
$briefEsTemplate = Join-Path $repoRoot "skills\content-engine\assets\templates\brand-brief-formulario-es.yaml"
$briefEsTarget = Join-Path $repoRoot "content-engine-runtime\briefs\brand-brief-formulario-es.yaml"
$publishTemplate = Join-Path $repoRoot "skills\content-engine\assets\templates\publish-payload.json"
$publishTarget = Join-Path $repoRoot "content-engine-runtime\publish\publish-request.json"
$requestTemplate = Join-Path $repoRoot "skills\content-engine\assets\templates\content-request.md"
$requestTarget = Join-Path $repoRoot "content-engine-runtime\templates\content-request.md"

Write-Host "Limpiando corridas anteriores..."
if (Test-Path $runsPath) {
    Get-ChildItem -LiteralPath $runsPath -Force | Remove-Item -Recurse -Force
}

Write-Host "Restaurando plantillas base..."
Copy-Item -LiteralPath $briefTemplate -Destination $briefTarget -Force
Copy-Item -LiteralPath $briefEsTemplate -Destination $briefEsTarget -Force
Copy-Item -LiteralPath $publishTemplate -Destination $publishTarget -Force
Copy-Item -LiteralPath $requestTemplate -Destination $requestTarget -Force

Write-Host "Verificando estructura..."
& python .\scripts\verify_template.py --workspace .
if ($LASTEXITCODE -ne 0) {
    throw "La verificacion final fallo."
}

Write-Host ""
Write-Host "Repo listo para configurar una empresa nueva desde cero."
