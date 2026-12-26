@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if %ERRORLEVEL%==0 (
  py -3 install.py %*
) else (
  python install.py %*
)
echo.
pause
