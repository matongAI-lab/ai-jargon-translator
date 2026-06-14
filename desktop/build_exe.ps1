param(
  [string]$Python = "python"
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")

Push-Location $ProjectRoot
try {
  & $Python -m PyInstaller `
    --clean `
    --noconsole `
    --onefile `
    --name "AI-Jargon-Translator" `
    --add-data "data\terms.json;data" `
    "desktop\ai_jargon_translator.py"
}
finally {
  Pop-Location
}
