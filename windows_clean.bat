@echo off
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
cd /d "%~dp0source"
call ..\venv\Scripts\activate.bat

:wait
if exist config.py goto go
timeout /t 2 /nobreak >nul
goto wait

:go
timeout /t 8 /nobreak >nul

:loop
python clean.py
timeout /t 5 /nobreak >nul
goto loop
