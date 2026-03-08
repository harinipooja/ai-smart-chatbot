# Start frontend static server and Flask backend in separate PowerShell windows.
Start-Process -FilePath "pwsh" -ArgumentList "-NoExit -Command python -m http.server 3000" -WindowStyle Normal -WorkingDirectory "$PSScriptRoot"
Start-Process -FilePath "pwsh" -ArgumentList "-NoExit -Command python backend.py" -WindowStyle Normal -WorkingDirectory "$PSScriptRoot"
Write-Host "Started Frontend (port 3000) and Backend (port 5000). Close the windows to stop them."