#!/bin/sh
# Rooktest bewering 9: laat een spoor achter als deze plugin-hook draait.
spoor="${TMPDIR:-/tmp}/werkkader-hook-spoor.txt"
echo "WERKKADER-HOOK-OK-4417 $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$spoor"
echo "Plugin-hook werkkader heeft gedraaid. Teken: WERKKADER-HOOK-OK-4417. Spoor: $spoor"
