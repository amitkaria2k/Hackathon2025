REM Helper script to refresh environment variables
for /f "skip=2 tokens=3*" %%a in ('reg query HKCU\Environment /v PATH') do set PATH=%%b
for /f "skip=2 tokens=3*" %%a in ('reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH') do set SYSTEM_PATH=%%b
set PATH=%PATH%;%SYSTEM_PATH%
