One-click helpers for VS Code Speech

Files:
- `install-vscode-speech.ps1` and `install-vscode-speech.bat` — Installs the Microsoft VS Code Speech extension using the `code` CLI, copies a recommended keybinding snippet to the clipboard, opens your `keybindings.json` for editing, and opens Windows microphone privacy settings.
- `set-keybinding-clip.ps1` and `set-keybinding-clip.bat` — Copies the recommended keybinding snippet to the clipboard and opens `keybindings.json` for manual paste.

How to use:
1. Double-click `scripts\install-vscode-speech.bat` to run the installer and helper actions. If the script reports that the `code` CLI is missing, open VS Code and run the Command Palette action `Shell Command: Install 'code' command in PATH` (on mac/linux) or add `code` to PATH on Windows.
2. After install, open the Command Palette in VS Code and run the speech extension's "Start Listening" command; note the exact command id shown and replace the placeholder in the pasted snippet with that id.
3. Save your `keybindings.json` and reload VS Code if prompted.

Notes:
- The snippet uses the shortcut `Ctrl+Alt+V`.
- The scripts do not automatically detect the extension's command id; you must paste the real command id into the snippet (replace `<replace.with.extension.command.id>`). See `docs/vscode-speech-setup.md` for more details.
- Running PowerShell scripts by double-click may be blocked by execution policy. The included .bat wrappers run them with `-ExecutionPolicy Bypass` for convenience.

If you want, I can try to detect the command id automatically by inspecting the extension files (requires network access to fetch the extension manifest). Tell me if you'd like me to attempt that.