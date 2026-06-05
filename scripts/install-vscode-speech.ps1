# Install VS Code Speech and prepare keybinding snippet
# Run this by double-clicking the bundled .bat wrapper or from an elevated PowerShell if needed.

if (-not (Get-Command code -ErrorAction SilentlyContinue)) {
    Write-Host "The 'code' CLI was not found in PATH. Open VS Code and run 'Shell Command: Install 'code' command in PATH' (Command Palette) then re-run this script." -ForegroundColor Yellow
    pause
    exit 1
}

Write-Host "Installing Microsoft.vscode-speech..."
code --install-extension Microsoft.vscode-speech

Write-Host "Installation command finished. If VS Code prompts to reload, please reload or restart the app." -ForegroundColor Green
Write-Host "Detecting installed extension to extract command id..." -ForegroundColor Cyan

# Try to locate the installed extension folder
$extRoot = Join-Path $env:USERPROFILE ".vscode\extensions"
$extDir = $null
if (Test-Path $extRoot) {
    $extDir = Get-ChildItem -Path $extRoot -Directory |
        Where-Object { $_.Name -match 'vscode-speech' -or $_.Name -match 'speech' } |
        Sort-Object LastWriteTime -Descending | Select-Object -First 1
}

$commandId = $null
if ($extDir -and (Test-Path (Join-Path $extDir.FullName 'package.json'))) {
    try {
        $pkg = Get-Content -Raw -Path (Join-Path $extDir.FullName 'package.json') | ConvertFrom-Json
        if ($pkg.contributes -and $pkg.contributes.commands) {
            $cmds = $pkg.contributes.commands
            # Prefer a command whose title mentions Start Listening
            $match = $cmds | Where-Object { $_.title -match '(?i)start\s*list' } | Select-Object -First 1
            if (-not $match) {
                $match = $cmds | Where-Object { $_.title -match '(?i)listen|speech' } | Select-Object -First 1
            }
            if ($match) { $commandId = $match.command }
        }
    } catch {
        Write-Host "Could not parse extension package.json: $_" -ForegroundColor Yellow
    }
}

# Prepare the keybinding entry
$kbEntry = @{
    key = 'ctrl+alt+v'
    command = ($commandId -or '<replace.with.extension.command.id>')
    when = 'editorTextFocus'
}

# Try to write/update the user's keybindings.json
$kbPath = Join-Path $env:APPDATA "Code\User\keybindings.json"
try {
    if (Test-Path $kbPath) {
        $raw = Get-Content -Raw -Path $kbPath
        try {
            $arr = $raw | ConvertFrom-Json
            if (-not ($arr -is [System.Array])) { $arr = @($arr) }
        } catch {
            # If parsing fails, back up and start a new array
            Copy-Item $kbPath "${kbPath}.backup" -Force
            $arr = @()
        }
    } else {
        $arr = @()
    }

    # Only add if command not already present
    $exists = $false
    foreach ($item in $arr) { if ($item.command -eq $kbEntry.command -and $item.key -eq $kbEntry.key) { $exists = $true } }
    if (-not $exists) {
        $arr += $kbEntry
        $jsonOut = $arr | ConvertTo-Json -Depth 5
        $jsonOut | Out-File -Encoding UTF8 -FilePath $kbPath
        Write-Host "Added keybinding to $kbPath" -ForegroundColor Green
    } else {
        Write-Host "Keybinding already present in $kbPath" -ForegroundColor Yellow
    }

    # Copy snippet to clipboard as fallback/visibility
    $snippet = $jsonOut
    try { $snippet | Set-Clipboard; Write-Host "Keybinding JSON copied to clipboard." -ForegroundColor Green } catch { Write-Host "Could not copy to clipboard; snippet printed below:" -ForegroundColor Yellow; Write-Host $snippet }

    # Open the keybindings file in VS Code
    code $kbPath
} catch {
    Write-Host "Failed to update keybindings.json: $_" -ForegroundColor Yellow
    Write-Host "Opening Keyboard Shortcuts (JSON) in VS Code for manual paste..." -ForegroundColor Yellow
    code --command workbench.action.openGlobalKeybindingsFile
}

# Open Windows microphone privacy settings
Start-Process "ms-settings:privacy-microphone"

if ($commandId) {
    Write-Host "Successfully detected command id: $commandId and installed keybinding." -ForegroundColor Cyan
} else {
    Write-Host "Could not automatically detect the command id. The keybinding was added with a placeholder; replace <replace.with.extension.command.id> if present." -ForegroundColor Yellow
}
pause