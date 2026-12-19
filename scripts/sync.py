#!/usr/bin/env python3
"""Vult de blokken tussen markers in CLAUDE.md met de tekst uit blokken/.

Gebruik: sync.py <repo>          schrijft de blokken
         sync.py --check <repo>  meldt verschil, exit 1, schrijft niets
Marker: <!-- werkkader:begin NAAM --> ... <!-- werkkader:end NAAM -->
"""
import pathlib, re, sys

BRON = pathlib.Path(__file__).resolve().parent.parent / "blokken"
PATROON = re.compile(
    r"(<!-- werkkader:begin (?P<naam>[\w-]+) -->\n)(?P<inhoud>.*?)(<!-- werkkader:end (?P=naam) -->)",
    re.S,
)

def main(argv):
    check = "--check" in argv
    args = [a for a in argv if a != "--check"]
    doel = pathlib.Path(args[0] if args else ".") / "CLAUDE.md"
    tekst = doel.read_text()
    verschil = []

    def vervang(m):
        bestand = BRON / f"{m['naam']}.md"
        if not bestand.exists():
            print(f"onbekend blok: {m['naam']}", file=sys.stderr)
            verschil.append(m["naam"])
            return m.group(0)
        nieuw = bestand.read_text()
        if nieuw != m["inhoud"]:
            verschil.append(m["naam"])
        return m.group(1) + nieuw + m.group(4)

    uit = PATROON.sub(vervang, tekst)
    if check:
        for naam in verschil:
            print(f"werkkader: blok '{naam}' in {doel} wijkt af van werkkader. Draai sync.py.")
        return 1 if verschil else 0
    if uit != tekst:
        doel.write_text(uit)
        print(f"bijgewerkt: {', '.join(verschil)}")
    return 0

sys.exit(main(sys.argv[1:]))
