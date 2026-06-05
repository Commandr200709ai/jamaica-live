# Attempt to detect the extension's command id and add the recommended keybinding to keybindings.json.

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

$kbEntry = @{
  key = 'ctrl+alt+v'
  command = ($commandId -or '<replace.with.extension.command.id>')
  when = 'editorTextFocus'
}

$kbPath = Join-Path $env:APPDATA "Code\User\keybindings.json"
try {
  if (Test-Path $kbPath) {
    $raw = Get-Content -Raw -Path $kbPath
    try {
      $arr = $raw | ConvertFrom-Json
      if (-not ($arr -is [System.Array])) { $arr = @($arr) }
    } catch {
      Copy-Item $kbPath "${kbPath}.backup" -Force
      $arr = @()
    }
  } else {
    $arr = @()
  }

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

  # Copy snippet to clipboard as fallback
  $snippet = ($arr | ConvertTo-Json -Depth 5)
  try { $snippet | Set-Clipboard; Write-Host "Keybinding JSON copied to clipboard." -ForegroundColor Green } catch { Write-Host "Could not copy to clipboard; snippet printed below:" -ForegroundColor Yellow; Write-Host $snippet }

  code $kbPath
} catch {
  Write-Host "Failed to update keybindings.json: $_" -ForegroundColor Yellow
  code --command workbench.action.openGlobalKeybindingsFile
}

if ($commandId) { Write-Host "Detected command id: $commandId" -ForegroundColor Cyan } else { Write-Host "Command id not detected; edit the entry to set the correct command id." -ForegroundColor Yellow }
pause