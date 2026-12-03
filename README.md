# Shot Ledger

Keep a plain-text injection log in Sublime Text.

Made for people on weekly injections (for example GLP-1 medicines) who prefer a simple text file to an app. Your log stays a normal file you own.

Works offline. Nothing is saved or sent anywhere except the file you edit.

Logging only: it never recommends or calculates doses. Follow your medicine's instructions and your healthcare provider.

## Commands

Open the command palette (`Ctrl+Shift+P`, or `Cmd+Shift+P` on macOS) and type **Shot Ledger**.

### Shot Ledger: Insert Log Entry

Inserts a dated log line at each cursor:

```
2026-12-03 | medication: | dose (as prescribed): | site: Thigh, left | side effects: | notes:
```

Fill in the blank fields yourself.

The site is a rotation suggestion. The command reads the current file and picks the least recently used of six sites:

- Abdomen, left / Abdomen, right
- Thigh, left / Thigh, right
- Upper arm, left / Upper arm, right

Sites you have never logged come first. So keep the whole log in one file, and the rotation works automatically:

```
2026-11-19 | medication: ... | site: Abdomen, left | ...
2026-11-26 | medication: ... | site: Abdomen, right | ...
2026-12-03 | medication: ... | site: Thigh, left | ...
```

You can change the suggested site by editing the line. The next suggestion uses whatever the file says.

### Shot Ledger: Days Until Shot Day

Pick your weekly shot day (Monday to Sunday) from the list.

The status bar shows `Shot Ledger: 3 days until Friday`, or `shot day is today`.

## Install

Package Control: **Install Package** → **ShotLedger**. Requires Sublime Text 4.

No settings and no default key bindings. To bind a key, add to your key bindings file, for example:

```json
{ "keys": ["ctrl+alt+l"], "command": "shot_ledger_insert_entry" }
```

Command names: `shot_ledger_insert_entry`, `shot_ledger_countdown`.

## Notes

More about rotating injection sites: https://bluedoseapp.com/features/injection-site-rotation-app/

MIT License.
