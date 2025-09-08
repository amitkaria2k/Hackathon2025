@echo off
REM ================================================================
REM AI Documentation Assistant - Automated Windows Installer
REM ================================================================
REM This script will automatically install everything needed to run
REM the AI Documentation Assistant on a Windows laptop
REM ================================================================

echo.
echo ================================================================
echo    AI DOCUMENTATION ASSISTANT - AUTOMATED INSTALLER
echo ================================================================
echo.
echo This will install:
echo  - Python 3.11
echo  - Git for Windows  
echo  - Project files from GitHub
echo  - All required dependencies
echo  - Desktop shortcuts
echo.
echo Press any key to continue or Ctrl+C to cancel...
pause >nul

REM Create installation directory
set INSTALL_DIR=%USERPROFILE%\AIDocAssistant
echo Creating installation directory: %INSTALL_DIR%
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"
cd /d "%INSTALL_DIR%"

REM Download and install Python 3.11 silently
echo.
echo [1/5] Installing Python 3.11...
echo Downloading Python installer...
powershell -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe' -OutFile 'python-installer.exe'"

echo Installing Python silently...
python-installer.exe /quiet InstallAllUsers=0 PrependPath=1 Include_test=0
if %errorlevel% neq 0 (
    echo ERROR: Python installation failed
    pause
    exit /b 1
)

REM Wait for Python installation to complete
timeout /t 10 >nul

REM Download and install Git silently
echo.
echo [2/5] Installing Git for Windows...
echo Downloading Git installer...
powershell -Command "Invoke-WebRequest -Uri 'https://github.com/git-for-windows/git/releases/download/v2.42.0.windows.2/Git-2.42.0.2-64-bit.exe' -OutFile 'git-installer.exe'"

echo Installing Git silently...
git-installer.exe /VERYSILENT /NORESTART /NOCANCEL /SP- /CLOSEAPPLICATIONS /RESTARTAPPLICATIONS /COMPONENTS="icons,ext\reg\shellhere,assoc,assoc_sh"
if %errorlevel% neq 0 (
    echo ERROR: Git installation failed
    pause
    exit /b 1
)

REM Wait for Git installation to complete
timeout /t 15 >nul

REM Refresh environment variables
call "%USERPROFILE%\AIDocAssistant\refresh_env.bat"

REM Clone the project repository
echo.
echo [3/5] Downloading AI Documentation Assistant...
echo Cloning project from GitHub...

REM Try multiple methods to ensure Git works
set PATH=%PATH%;C:\Program Files\Git\cmd;C:\Program Files\Git\bin
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Setting up Git path...
    set PATH=C:\Program Files\Git\cmd;C:\Program Files\Git\bin;%PATH%
)

git clone https://github.com/amitkaria2k/Hackathon2025.git
if %errorlevel% neq 0 (
    echo ERROR: Failed to clone repository
    echo Please check your internet connection
    pause
    exit /b 1
)

cd Hackathon2025

REM Create Python virtual environment
echo.
echo [4/5] Setting up Python environment...
echo Creating virtual environment...

REM Refresh Python path
set PATH=%USERPROFILE%\AppData\Local\Programs\Python\Python311;%USERPROFILE%\AppData\Local\Programs\Python\Python311\Scripts;%PATH%

python -m venv ai_docs_env
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo Activating virtual environment...
call ai_docs_env\Scripts\activate.bat

echo Installing required packages...
REM Install packages one by one to handle any network issues
python -m pip install --upgrade pip
python -m pip install fastapi==0.104.1
python -m pip install uvicorn==0.24.0
python -m pip install jinja2==3.1.2
python -m pip install python-multipart==0.0.6
python -m pip install pydantic==2.5.0
python -m pip install sqlalchemy==2.0.23
python -m pip install python-dotenv==1.0.0

REM Install optional packages (skip if they fail due to network issues)
echo Installing optional packages...
python -m pip install openai --timeout 30 || echo Warning: OpenAI package installation failed - will use mock mode
python -m pip install office365-rest-python-client --timeout 30 || echo Warning: SharePoint integration will use mock mode
python -m pip install atlassian-python-api --timeout 30 || echo Warning: Jira integration will use mock mode

REM Create environment file
echo.
echo [5/5] Setting up configuration...
echo Creating environment configuration...

echo # AI Documentation Assistant Configuration > .env
echo # Azure OpenAI Settings >> .env
echo AZURE_OPENAI_ENDPOINT=https://oai.azure.com/portal >> .env
echo AZURE_OPENAI_API_KEY=your_api_key_here >> .env
echo AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4 >> .env
echo. >> .env
echo # SharePoint Configuration >> .env
echo SHAREPOINT_SITE_URL=https://company.sharepoint.com/sites/ProjectManagement >> .env
echo SHAREPOINT_USERNAME=your_username >> .env
echo SHAREPOINT_PASSWORD=your_password >> .env
echo. >> .env
echo # Jira Configuration >> .env
echo JIRA_SERVER=https://company.atlassian.net >> .env
echo JIRA_USERNAME=your_username >> .env
echo JIRA_API_TOKEN=your_api_token >> .env

REM Create desktop shortcuts
echo Creating desktop shortcuts...

REM Create batch file to start the demo
echo @echo off > start_demo.bat
echo cd /d "%CD%" >> start_demo.bat
echo call ai_docs_env\Scripts\activate.bat >> start_demo.bat
echo echo Starting AI Documentation Assistant Demo... >> start_demo.bat
echo echo Demo will be available at: http://localhost:8000 >> start_demo.bat
echo python demo_server.py >> start_demo.bat
echo pause >> start_demo.bat

REM Create desktop shortcut
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\AI Documentation Assistant.lnk'); $Shortcut.TargetPath = '%CD%\start_demo.bat'; $Shortcut.WorkingDirectory = '%CD%'; $Shortcut.Description = 'AI Documentation Assistant Demo'; $Shortcut.Save()"

REM Create Start Menu shortcut
if not exist "%USERPROFILE%\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\AI Documentation Assistant" mkdir "%USERPROFILE%\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\AI Documentation Assistant"
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\AI Documentation Assistant\AI Documentation Assistant.lnk'); $Shortcut.TargetPath = '%CD%\start_demo.bat'; $Shortcut.WorkingDirectory = '%CD%'; $Shortcut.Description = 'AI Documentation Assistant Demo'; $Shortcut.Save()"

REM Create quick demo scripts
echo @echo off > run_software_demo.bat
echo cd /d "%CD%" >> run_software_demo.bat
echo call ai_docs_env\Scripts\activate.bat >> run_software_demo.bat
echo python demo_use_case_1.py >> run_software_demo.bat
echo pause >> run_software_demo.bat

echo @echo off > run_construction_demo.bat
echo cd /d "%CD%" >> run_construction_demo.bat
echo call ai_docs_env\Scripts\activate.bat >> run_construction_demo.bat
echo python demo_use_case_2.py >> run_construction_demo.bat
echo pause >> run_construction_demo.bat

echo @echo off > run_integration_demo.bat
echo cd /d "%CD%" >> run_integration_demo.bat
echo call ai_docs_env\Scripts\activate.bat >> run_integration_demo.bat
echo python integration_demo.py >> run_integration_demo.bat
echo pause >> run_integration_demo.bat

REM Clean up installers
cd /d "%INSTALL_DIR%"
del python-installer.exe 2>nul
del git-installer.exe 2>nul

echo.
echo ================================================================
echo              INSTALLATION COMPLETED SUCCESSFULLY!
echo ================================================================
echo.
echo The AI Documentation Assistant has been installed to:
echo %CD%
echo.
echo You can now:
echo  1. Double-click the desktop shortcut "AI Documentation Assistant"
echo  2. Or run demos directly:
echo     - run_software_demo.bat
echo     - run_construction_demo.bat  
echo     - run_integration_demo.bat
echo.
echo The main demo will be available at: http://localhost:8000
echo.
echo Next steps:
echo  1. Configure your Azure OpenAI keys in the .env file
echo  2. Update SharePoint/Jira settings if needed
echo  3. Run the demos and enjoy!
echo.
echo Press any key to finish...
pause >nul

REM Open the project folder
explorer "%CD%"

exit /b 0
