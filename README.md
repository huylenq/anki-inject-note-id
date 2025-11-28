# Anki Inject Note ID

A minimal Anki add-on that injects the note ID into the card's JavaScript context as `window.ankiNoteId`.

## Installation

Copy this folder to your Anki add-ons directory:
- macOS: `~/Library/Application Support/Anki2/addons21/`
- Linux: `~/.local/share/Anki2/addons21/`
- Windows: `%APPDATA%\Anki2\addons21\`

## Usage

In your card template JavaScript, access the note ID via:

```javascript
let noteId = window.ankiNoteId;
```

## Use Case

This was created to enable Obsidian deeplinks from Anki cards. The [Obsidian_to_Anki](https://github.com/Pseudonium/Obsidian_to_Anki) plugin stores Anki note IDs in markdown files as `<!--ID: xxx-->` comments. By exposing `window.ankiNoteId`, card JavaScript can construct Obsidian search queries to jump directly to the source flashcard.
