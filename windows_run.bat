@echo off
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
rem Optional: AI image protection key. Remove "rem" and put your key.
rem set ANTHROPIC_API_KEY=
rem set REDIS_HOST=127.0.0.1

cd /d "%~dp0"
if not exist venv\Scripts\activate.bat goto noinstall
call venv\Scripts\activate.bat
cd source
del config.py 2>nul
start "bot-cleaner" /min cmd /c ""%~dp0windows_clean.bat""

:loop
python main.py
echo.
echo Bot stopped. Restarting in 5 seconds (close this window to stop it) ...
timeout /t 5 /nobreak >nul
goto loop

:noinstall
echo Run windows_install.bat first.
pause
exit /b 1
