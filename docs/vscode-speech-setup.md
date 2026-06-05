VS Code Speech — Quick Setup & Recommended Keybinding

This short guide helps you install and configure the Microsoft `VS Code Speech` extension and assign a recommended hotkey to start/stop listening.

Recommended keybinding
- Suggested shortcut: Ctrl+Alt+V (Windows)
   - Choose a different combo if you already use it.

Steps
1. Install the extension
   - Open Extensions (`Ctrl+Shift+X`), search for "VS Code Speech" (publisher: Microsoft) and click Install.
   - When prompted, choose **Install Locally** so the extension runs on your laptop and can access the microphone.

2. Reload VS Code if prompted (or restart the app).

3. Find the exact command ID
   - Open the Command Palette (`Ctrl+Shift+P`) and type "Start Listening" (or the command name shown by the extension).
   - To find the command ID for JSON binding: open `Help` → `Toggle Developer Tools` → Console, then run the command from the palette and inspect output, or check the extension's README for the command identifier.

4. Assign the keybinding (GUI method)
   - Open Keyboard Shortcuts (`Ctrl+K Ctrl+S`).
   - Search for the extension command (e.g., "Start Listening").
   - Right-click the command → `Change Keybinding`, press `Ctrl+Alt+L`, and Save.

5. Assign the keybinding (JSON method)
   - Open `Preferences: Open Keyboard Shortcuts (JSON)` from Command Palette.
   - Add a binding like the example below, replacing the `command` value with the extension's actual command id:

```json
[
   {
      "key": "ctrl+alt+v",
      "command": "<replace.with.extension.command.id>",
      "when": "editorTextFocus"
   }
]
```

6. Start/stop listening
   - Use the assigned shortcut or the Command Palette command to toggle listening. The extension may also show status in the status bar.

Troubleshooting notes
- If the microphone access is blocked, open Windows Settings → Privacy & security → Microphone and allow apps to use it; ensure Visual Studio Code is allowed.
- If audio doesn't work, confirm the extension is installed locally (not in the remote Codespace). Reinstall locally if necessary.
- Check extension output: `View` → `Output` → select the extension from the dropdown for logs.

If you want, I can provide an exact JSON snippet with the correct `command` id once you tell me the command name shown in the Command Palette (for example: `Start Listening`).