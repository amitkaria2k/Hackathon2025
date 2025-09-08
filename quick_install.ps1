# AI Documentation Assistant - One-Click Installer
# This is the simplest possible installation method

Write-Host "🎯 AI Documentation Assistant - Quick Installer" -ForegroundColor Cyan
Write-Host "=================================================" -ForegroundColor Cyan

# Create temp directory
$TempDir = "$env:TEMP\AIDocAssistant"
if (Test-Path $TempDir) { Remove-Item $TempDir -Recurse -Force }
New-Item -ItemType Directory -Path $TempDir | Out-Null

# Download the main installer
try {
    Write-Host "📥 Downloading installer..." -ForegroundColor Yellow
    $InstallerUrl = "https://raw.githubusercontent.com/amitkaria2k/Hackathon2025/main/install_ai_docs_assistant.ps1"
    $InstallerPath = "$TempDir\installer.ps1"
    
    Invoke-WebRequest -Uri $InstallerUrl -OutFile $InstallerPath -UseBasicParsing
    
    Write-Host "🚀 Starting installation..." -ForegroundColor Green
    
    # Run the main installer
    PowerShell -ExecutionPolicy Bypass -File $InstallerPath -NoConfirm
    
    Write-Host "✅ Installation completed!" -ForegroundColor Green
}
catch {
    Write-Host "❌ Installation failed: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Please check your internet connection and try again." -ForegroundColor Yellow
}

# Cleanup
Remove-Item $TempDir -Recurse -Force -ErrorAction SilentlyContinue
