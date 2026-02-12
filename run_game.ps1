# Run the number guessing game (PowerShell)
# Usage: .\run_game.ps1 [attempts]  or  .\run_game.ps1 -Attempts 5
# If execution policy blocks this script, use: .\run_game_ps1.bat  (or: powershell -ExecutionPolicy Bypass -File .\run_game.ps1)
param([string]$Attempts)
Set-Location $PSScriptRoot
if ($Attempts) {
    & "$PSScriptRoot\venv\Scripts\python.exe" -m src.start_game $Attempts
} else {
    & "$PSScriptRoot\venv\Scripts\python.exe" -m src.start_game
}
if ($Host.Name -eq 'ConsoleHost') { Read-Host 'Press Enter to close' }
