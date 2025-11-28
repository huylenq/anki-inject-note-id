"""
Inject Note ID Add-on
Injects the Anki note ID into JavaScript context as window.ankiNoteId
"""

from aqt import gui_hooks


def inject_note_id(html: str, card, context: str) -> str:
    """Inject note ID into card HTML as a JavaScript global variable."""
    nid = card.nid
    script = f'<script>window.ankiNoteId = {nid};</script>'
    return script + html  # Prepend so it runs before other scripts


gui_hooks.card_will_show.append(inject_note_id)
