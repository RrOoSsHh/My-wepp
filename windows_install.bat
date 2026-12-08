@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo [1/4] Checking Python 3.9 ...
py -3.9 --version >nul 2>nul
if errorlevel 1 goto nopython

echo [2/4] Creating virtual environment ...
if not exist venv py -3.9 -m venv venv
call venv\Scripts\activate.bat

echo [3/4] Installing libraries (can take several minutes) ...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 goto pipfail

echo [4/4] Settings ...
rem Single bot only: token.txt + Dev.txt inside source. For the factory just run windows_factory.bat (it asks for its own token).
if exist source\token.txt goto have_token
set /p BOT_TOKEN=Paste the bot token from BotFather: 
>source\token.txt echo %BOT_TOKEN%
del source\information.py 2>nul
:have_token
if exist source\Dev.txt goto have_owner
set /p OWNER_ID=Owner Telegram ID (press Enter for 7716872374): 
if "%OWNER_ID%"=="" set OWNER_ID=7716872374
>source\Dev.txt echo %OWNER_ID%
:have_owner

echo.
where ffmpeg >nul 2>nul
if errorlevel 1 echo WARNING: ffmpeg not found in PATH. Voice features will not work until you install it.
powershell -NoProfile -Command "try{(New-Object Net.Sockets.TcpClient('127.0.0.1',6379)).Close();exit 0}catch{exit 1}"
if errorlevel 1 echo WARNING: Redis is not running on 127.0.0.1:6379. The bot will not start without it.
echo.
echo Done.
echo  - To run ONE bot:   windows_run.bat
echo  - To run the FACTORY: windows_factory.bat
pause
exit /b 0

:nopython
echo Python 3.9 was not found.
echo Install Python 3.9.13 (64-bit) from python.org and tick "Add python.exe to PATH", then run this file again.
pause
exit /b 1

:pipfail
echo.
echo A library failed to install. Copy the error above and send it to me.
pause
exit /b 1
