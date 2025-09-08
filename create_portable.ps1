# AI Documentation Assistant - Portable Version Creator
# This creates a self-contained portable version

param(
    [string]$OutputPath = "$env:USERPROFILE\Desktop\AIDocAssistant_Portable"
)

Write-Host "🎯 Creating Portable AI Documentation Assistant" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan

# Create portable directory structure
$PortableDir = $OutputPath
if (Test-Path $PortableDir) {
    Write-Host "Removing existing portable directory..." -ForegroundColor Yellow
    Remove-Item $PortableDir -Recurse -Force
}

New-Item -ItemType Directory -Path $PortableDir | Out-Null
New-Item -ItemType Directory -Path "$PortableDir\app" | Out-Null
New-Item -ItemType Directory -Path "$PortableDir\python" | Out-Null

Write-Host "📁 Created portable directory: $PortableDir" -ForegroundColor Green

# Download portable Python
Write-Host "📥 Downloading portable Python..." -ForegroundColor Yellow
$PythonUrl = "https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip"
$PythonZip = "$PortableDir\python.zip"

try {
    Invoke-WebRequest -Uri $PythonUrl -OutFile $PythonZip -UseBasicParsing
    
    # Extract Python
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    [System.IO.Compression.ZipFile]::ExtractToDirectory($PythonZip, "$PortableDir\python")
    Remove-Item $PythonZip
    
    Write-Host "✅ Python extracted successfully" -ForegroundColor Green
}
catch {
    Write-Host "❌ Failed to download Python: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Configure Python for portable use
$pythonPth = @"
python311.zip
.
Lib\site-packages
"@
$pythonPth | Out-File -FilePath "$PortableDir\python\python311._pth" -Encoding ASCII

# Download get-pip
Write-Host "📥 Setting up pip..." -ForegroundColor Yellow
try {
    $getPipUrl = "https://bootstrap.pypa.io/get-pip.py"
    $getPipPath = "$PortableDir\python\get-pip.py"
    Invoke-WebRequest -Uri $getPipUrl -OutFile $getPipPath -UseBasicParsing
    
    # Install pip
    Set-Location "$PortableDir\python"
    & ".\python.exe" "get-pip.py" --no-warn-script-location
    
    Write-Host "✅ Pip installed successfully" -ForegroundColor Green
}
catch {
    Write-Host "❌ Failed to setup pip: $($_.Exception.Message)" -ForegroundColor Red
}

# Copy application files
Write-Host "📋 Copying application files..." -ForegroundColor Yellow
$CurrentDir = Split-Path -Parent $MyInvocation.MyCommand.Path

$FilesToCopy = @(
    "*.py",
    "src",
    "templates", 
    "static",
    "requirements.txt",
    "README.md",
    ".env.example"
)

foreach ($pattern in $FilesToCopy) {
    $items = Get-ChildItem -Path $CurrentDir -Filter $pattern -Recurse | Where-Object { 
        $_.FullName -notlike "*ai_docs_env*" -and 
        $_.FullName -notlike "*__pycache__*" -and
        $_.FullName -notlike "*.git*"
    }
    
    foreach ($item in $items) {
        $relativePath = $item.FullName.Substring($CurrentDir.Length + 1)
        $destPath = Join-Path "$PortableDir\app" $relativePath
        $destDir = Split-Path -Parent $destPath
        
        if (-not (Test-Path $destDir)) {
            New-Item -ItemType Directory -Path $destDir -Force | Out-Null
        }
        
        Copy-Item $item.FullName $destPath -Force
    }
}

# Install Python packages
Write-Host "📦 Installing Python packages..." -ForegroundColor Yellow
Set-Location "$PortableDir\python"

$packages = @(
    "fastapi==0.104.1",
    "uvicorn==0.24.0",
    "jinja2==3.1.2", 
    "python-multipart==0.0.6",
    "pydantic==2.5.0",
    "sqlalchemy==2.0.23",
    "python-dotenv==1.0.0"
)

foreach ($package in $packages) {
    Write-Host "Installing $package..." -ForegroundColor White
    & ".\python.exe" -m pip install $package --no-warn-script-location
}

# Create launcher scripts
Write-Host "🚀 Creating launcher scripts..." -ForegroundColor Yellow

# Main launcher
$launcherContent = @"
@echo off
cd /d "%~dp0"
echo 🎯 AI Documentation Assistant - Portable Version
echo ================================================
echo Starting demo server...
echo Demo will be available at: http://localhost:8000
echo.
python\python.exe app\demo_server.py
pause
"@
$launcherContent | Out-File -FilePath "$PortableDir\Start_AI_Documentation_Assistant.bat" -Encoding ASCII

# Demo launchers
$demoLaunchers = @{
    "Run_Software_Demo.bat" = "demo_use_case_1.py"
    "Run_Construction_Demo.bat" = "demo_use_case_2.py"
    "Run_Integration_Demo.bat" = "integration_demo.py"
    "Run_Judge_Presentation.bat" = "judge_presentation.py"
}

foreach ($launcher in $demoLaunchers.GetEnumerator()) {
    $content = @"
@echo off
cd /d "%~dp0"
echo 🎯 AI Documentation Assistant - $($launcher.Key -replace '\.bat$|Run_|_', ' ')
echo ================================================
python\python.exe app\$($launcher.Value)
pause
"@
    $content | Out-File -FilePath "$PortableDir\$($launcher.Key)" -Encoding ASCII
}

# Create README for portable version
$portableReadme = @"
# 🎯 AI Documentation Assistant - Portable Version

This is a completely self-contained, portable version of the AI Documentation Assistant.
No installation required - just run the batch files!

## 🚀 Quick Start

1. **Start Main Demo**: Double-click `Start_AI_Documentation_Assistant.bat`
   - Opens interactive web demo at http://localhost:8000

2. **Run Specific Demos**:
   - `Run_Software_Demo.bat` - Software development project demo
   - `Run_Construction_Demo.bat` - Construction project demo  
   - `Run_Integration_Demo.bat` - Enterprise integration demo
   - `Run_Judge_Presentation.bat` - Complete presentation guide

## 📁 What's Included

- ✅ Portable Python 3.11 (no system installation needed)
- ✅ All required Python packages pre-installed
- ✅ Complete AI Documentation Assistant application
- ✅ All demo scripts and use cases
- ✅ Configuration templates

## ⚙️ Configuration

1. Copy `.env.example` to `.env` in the `app` folder
2. Edit `.env` to add your Azure OpenAI keys and other settings
3. Restart the application

## 🔄 Updates

To update the application:
1. Download the latest portable version
2. Copy your `.env` file from the old version to the new one
3. Delete the old version

## 📞 Support

- Check README.md in the app folder for detailed documentation
- All demos include step-by-step instructions
- Configuration examples are provided

---
*Portable version created on $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')*
"@

$portableReadme | Out-File -FilePath "$PortableDir\README_PORTABLE.md" -Encoding UTF8

# Create desktop shortcut for portable version
Write-Host "🔗 Creating desktop shortcut..." -ForegroundColor Yellow
try {
    $WshShell = New-Object -comObject WScript.Shell
    $Shortcut = $WshShell.CreateShortcut("$env:USERPROFILE\Desktop\AI Documentation Assistant (Portable).lnk")
    $Shortcut.TargetPath = "$PortableDir\Start_AI_Documentation_Assistant.bat"
    $Shortcut.WorkingDirectory = $PortableDir
    $Shortcut.Description = "AI Documentation Assistant - Portable Version"
    $Shortcut.Save()
    
    Write-Host "✅ Desktop shortcut created" -ForegroundColor Green
}
catch {
    Write-Host "⚠️ Could not create desktop shortcut: $($_.Exception.Message)" -ForegroundColor Yellow
}

Write-Host @"

🎉 PORTABLE VERSION CREATED SUCCESSFULLY!
========================================

Location: $PortableDir
Size: $([math]::Round((Get-ChildItem $PortableDir -Recurse | Measure-Object -Property Length -Sum).Sum / 1MB, 1)) MB

📋 What you can do now:
  1. Copy the entire folder to any Windows computer
  2. No installation needed - just run the .bat files
  3. Share with colleagues via USB, network, or email
  4. Run demos directly from the folder

🚀 To start: Double-click "Start_AI_Documentation_Assistant.bat"

"@ -ForegroundColor Green

# Open the portable directory
Invoke-Item $PortableDir
