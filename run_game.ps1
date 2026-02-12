# Run the number guessing game (PowerShell)
# If execution policy blocks this script, use: .\run_game_ps1.bat  (or: powershell -ExecutionPolicy Bypass -File .\run_game.ps1)
Set-Location $PSScriptRoot
& "$PSScriptRoot\venv\Scripts\python.exe" -m src.start_game
if ($Host.Name -eq 'ConsoleHost') { Read-Host 'Press Enter to close' }
