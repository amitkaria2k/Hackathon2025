# AI Documentation Assistant - PowerShell Installer
# This provides an alternative installation method using PowerShell

param(
    [switch]$NoConfirm = $false
)

Write-Host @"
================================================================
    AI DOCUMENTATION ASSISTANT - POWERSHELL INSTALLER
================================================================
"@ -ForegroundColor Cyan

Write-Host "This will install:" -ForegroundColor Yellow
Write-Host "  - Python 3.11" -ForegroundColor White
Write-Host "  - Git for Windows" -ForegroundColor White
Write-Host "  - Project files from GitHub" -ForegroundColor White
Write-Host "  - All required dependencies" -ForegroundColor White
Write-Host "  - Desktop shortcuts" -ForegroundColor White
Write-Host ""

if (-not $NoConfirm) {
    $confirm = Read-Host "Continue with installation? (Y/N)"
    if ($confirm -ne 'Y' -and $confirm -ne 'y') {
        Write-Host "Installation cancelled." -ForegroundColor Red
        exit 1
    }
}

# Set installation directory
$InstallDir = "$env:USERPROFILE\AIDocAssistant"
Write-Host "Creating installation directory: $InstallDir" -ForegroundColor Green

if (-not (Test-Path $InstallDir)) {
    New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
}
Set-Location $InstallDir

# Function to download files with progress
function Download-File {
    param($Url, $Output)
    try {
        Write-Host "Downloading: $([System.IO.Path]::GetFileName($Output))" -ForegroundColor Yellow
        Invoke-WebRequest -Uri $Url -OutFile $Output -UseBasicParsing
        return $true
    }
    catch {
        Write-Host "Failed to download: $Url" -ForegroundColor Red
        Write-Host $_.Exception.Message -ForegroundColor Red
        return $false
    }
}

# Install Python 3.11
Write-Host "`n[1/5] Installing Python 3.11..." -ForegroundColor Cyan
$pythonUrl = "https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe"
$pythonInstaller = "python-installer.exe"

if (Download-File $pythonUrl $pythonInstaller) {
    Write-Host "Installing Python silently..." -ForegroundColor Yellow
    $pythonProcess = Start-Process -FilePath $pythonInstaller -ArgumentList "/quiet", "InstallAllUsers=0", "PrependPath=1", "Include_test=0" -Wait -PassThru
    
    if ($pythonProcess.ExitCode -eq 0) {
        Write-Host "Python installed successfully!" -ForegroundColor Green
    } else {
        Write-Host "Python installation failed with exit code: $($pythonProcess.ExitCode)" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "Failed to download Python installer" -ForegroundColor Red
    exit 1
}

# Install Git for Windows
Write-Host "`n[2/5] Installing Git for Windows..." -ForegroundColor Cyan
$gitUrl = "https://github.com/git-for-windows/git/releases/download/v2.42.0.windows.2/Git-2.42.0.2-64-bit.exe"
$gitInstaller = "git-installer.exe"

if (Download-File $gitUrl $gitInstaller) {
    Write-Host "Installing Git silently..." -ForegroundColor Yellow
    $gitProcess = Start-Process -FilePath $gitInstaller -ArgumentList "/VERYSILENT", "/NORESTART", "/NOCANCEL", "/SP-", "/CLOSEAPPLICATIONS", "/RESTARTAPPLICATIONS" -Wait -PassThru
    
    if ($gitProcess.ExitCode -eq 0) {
        Write-Host "Git installed successfully!" -ForegroundColor Green
    } else {
        Write-Host "Git installation failed with exit code: $($gitProcess.ExitCode)" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "Failed to download Git installer" -ForegroundColor Red
    exit 1
}

# Refresh environment variables
Write-Host "Refreshing environment variables..." -ForegroundColor Yellow
$env:PATH = [System.Environment]::GetEnvironmentVariable("PATH", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("PATH", "User")

# Clone repository
Write-Host "`n[3/5] Downloading AI Documentation Assistant..." -ForegroundColor Cyan
try {
    # Add Git to PATH
    $env:PATH += ";C:\Program Files\Git\cmd;C:\Program Files\Git\bin"
    
    Write-Host "Cloning repository from GitHub..." -ForegroundColor Yellow
    & git clone https://github.com/amitkaria2k/Hackathon2025.git
    
    if (Test-Path "Hackathon2025") {
        Set-Location "Hackathon2025"
        Write-Host "Repository cloned successfully!" -ForegroundColor Green
    } else {
        throw "Repository directory not found after cloning"
    }
}
catch {
    Write-Host "Failed to clone repository: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Setup Python environment
Write-Host "`n[4/5] Setting up Python environment..." -ForegroundColor Cyan

# Add Python to PATH
$pythonPath = "$env:USERPROFILE\AppData\Local\Programs\Python\Python311"
$env:PATH = "$pythonPath;$pythonPath\Scripts;" + $env:PATH

try {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    & python -m venv ai_docs_env
    
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    & ".\ai_docs_env\Scripts\Activate.ps1"
    
    Write-Host "Upgrading pip..." -ForegroundColor Yellow
    & python -m pip install --upgrade pip
    
    Write-Host "Installing core packages..." -ForegroundColor Yellow
    $corePackages = @(
        "fastapi==0.104.1",
        "uvicorn==0.24.0", 
        "jinja2==3.1.2",
        "python-multipart==0.0.6",
        "pydantic==2.5.0",
        "sqlalchemy==2.0.23",
        "python-dotenv==1.0.0"
    )
    
    foreach ($package in $corePackages) {
        Write-Host "Installing $package..." -ForegroundColor White
        & python -m pip install $package
    }
    
    Write-Host "Installing optional packages..." -ForegroundColor Yellow
    $optionalPackages = @("openai", "office365-rest-python-client", "atlassian-python-api")
    
    foreach ($package in $optionalPackages) {
        try {
            Write-Host "Installing $package..." -ForegroundColor White
            & python -m pip install $package --timeout 30
        }
        catch {
            Write-Host "Warning: $package installation failed - will use mock mode" -ForegroundColor Yellow
        }
    }
    
    Write-Host "Python environment setup completed!" -ForegroundColor Green
}
catch {
    Write-Host "Failed to setup Python environment: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Create configuration
Write-Host "`n[5/5] Setting up configuration..." -ForegroundColor Cyan

$envContent = @"
# AI Documentation Assistant Configuration
# Azure OpenAI Settings
AZURE_OPENAI_ENDPOINT=https://oai.azure.com/portal
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4

# SharePoint Configuration
SHAREPOINT_SITE_URL=https://company.sharepoint.com/sites/ProjectManagement
SHAREPOINT_USERNAME=your_username
SHAREPOINT_PASSWORD=your_password

# Jira Configuration
JIRA_SERVER=https://company.atlassian.net
JIRA_USERNAME=your_username
JIRA_API_TOKEN=your_api_token
"@

$envContent | Out-File -FilePath ".env" -Encoding UTF8
Write-Host "Configuration file created!" -ForegroundColor Green

# Create batch files for easy launching
$startDemoContent = @"
@echo off
cd /d "$PWD"
call ai_docs_env\Scripts\activate.bat
echo Starting AI Documentation Assistant Demo...
echo Demo will be available at: http://localhost:8000
python demo_server.py
pause
"@

$startDemoContent | Out-File -FilePath "start_demo.bat" -Encoding ASCII

# Create demo scripts
$demoScripts = @{
    "run_software_demo.bat" = "demo_use_case_1.py"
    "run_construction_demo.bat" = "demo_use_case_2.py"
    "run_integration_demo.bat" = "integration_demo.py"
}

foreach ($script in $demoScripts.GetEnumerator()) {
    $content = @"
@echo off
cd /d "$PWD"
call ai_docs_env\Scripts\activate.bat
python $($script.Value)
pause
"@
    $content | Out-File -FilePath $script.Key -Encoding ASCII
}

# Create desktop shortcuts
Write-Host "Creating desktop shortcuts..." -ForegroundColor Yellow

$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("$env:USERPROFILE\Desktop\AI Documentation Assistant.lnk")
$Shortcut.TargetPath = "$PWD\start_demo.bat"
$Shortcut.WorkingDirectory = "$PWD"
$Shortcut.Description = "AI Documentation Assistant Demo"
$Shortcut.Save()

# Create Start Menu shortcut
$startMenuPath = "$env:USERPROFILE\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\AI Documentation Assistant"
if (-not (Test-Path $startMenuPath)) {
    New-Item -ItemType Directory -Path $startMenuPath -Force | Out-Null
}

$StartMenuShortcut = $WshShell.CreateShortcut("$startMenuPath\AI Documentation Assistant.lnk")
$StartMenuShortcut.TargetPath = "$PWD\start_demo.bat"
$StartMenuShortcut.WorkingDirectory = "$PWD"
$StartMenuShortcut.Description = "AI Documentation Assistant Demo"
$StartMenuShortcut.Save()

# Cleanup installers
Remove-Item "$InstallDir\python-installer.exe" -ErrorAction SilentlyContinue
Remove-Item "$InstallDir\git-installer.exe" -ErrorAction SilentlyContinue

Write-Host @"

================================================================
              INSTALLATION COMPLETED SUCCESSFULLY!
================================================================

The AI Documentation Assistant has been installed to:
$PWD

You can now:
 1. Double-click the desktop shortcut "AI Documentation Assistant"
 2. Or run demos directly:
    - run_software_demo.bat
    - run_construction_demo.bat  
    - run_integration_demo.bat

The main demo will be available at: http://localhost:8000

Next steps:
 1. Configure your Azure OpenAI keys in the .env file
 2. Update SharePoint/Jira settings if needed
 3. Run the demos and enjoy!

"@ -ForegroundColor Green

# Open the project folder
Invoke-Item $PWD

Write-Host "Press any key to finish..." -ForegroundColor Cyan
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
