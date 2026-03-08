@echo off
REM Start frontend static server on port 3000 and Flask backend on port 5000 in separate windows
start "Frontend" cmd /k "python -m http.server 3000"
start "Backend" cmd /k "python backend.py"

echo Launched Frontend and Backend. Close these windows to stop the servers.
pause