@echo off
setlocal
set "python=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
set "video=%~1"
if not defined video set "video=1"
if not exist "%python%" (
    echo Codex Python was not found.
    echo Run the app from the README using Python with the capstone dependencies installed.
    pause
    exit /b 1
)
echo Starting FIN-43900 Capstone Video %video% for Oladapo Olaniyan.
echo Leave this window open while recording. Press Ctrl+C when finished.
"%python%" "%~dp0app.py" --recording "%video%"
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
