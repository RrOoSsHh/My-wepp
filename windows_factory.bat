@echo off
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
rem Optional keys. Remove "rem" and fill in:
rem set ANTHROPIC_API_KEY=
rem set API_ID=
rem set API_HASH=
rem set REDIS_HOST=127.0.0.1

cd /d "%~dp0"
if not exist venv\Scripts\activate.bat goto noinstall
call venv\Scripts\activate.bat

:loop
python factory.py
echo.
echo Factory stopped. Restarting in 5 seconds (close this window to stop it) ...
echo Note: the bots already created keep running in the background.
timeout /t 5 /nobreak >nul
goto loop

:noinstall
echo Run windows_install.bat first.
pause
exit /b 1
