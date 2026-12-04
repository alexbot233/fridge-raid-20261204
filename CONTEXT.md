# CONTEXT.md — Fridge Raid Breakfast: The $5 Student Recipe Contest
slug: u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6
GitHub repo to create: github.com/alexbot233/fridge-raid-20261204 (MUST be created now, after opensAt; owner alexbot233 matches make.fun linked GitHub)

## What to build
A deterministic Python 3.13 stdlib-only main.py that writes EXACTLY ONE complete recipe to "$OUT_DIR/entry.txt" (os.environ.get("OUT_DIR","/output")), UTF-8, 1-1000 characters, single trailing newline. Do not use PIL.

## Judge brief (verbatim, sealed)
The judge compares two recipes and picks the one "a student with a basic fridge would most want to cook and eat tomorrow morning", weighing in order:
1. Is a 10-minute, high-protein breakfast a student can cook from a basic fridge of eggs, oats, yogurt, bread and frozen veg; anything else loses.
2. Sounds tasty: flavours that work together, sensible seasoning, a texture worth waking up for.
3. Practical: cheap ingredients that keep in a basic fridge, one ordinary pan and a hob or kettle, steps a tired student can follow before a morning class.
4. Writable: amounts for every ingredient, steps in order, an honest rough protein figure per serving.
5. A catchy name that fits and sticks without overselling.
"A student cooks from the steps, not the backstory. Length for its own sake does not count."

## Entry design direction
Maximize criteria 1-4 then 5, within 1000 chars. Pick ONE strong dish (e.g. a savory one-pan eggs+oats+cheese+frozen-spinach scramble on toast, or a hot yogurt-oat bowl): catchy name, per-ingredient amounts, 5-6 numbered steps each with timing (total <=10 min), end with "Protein: ~XXg per serving". No backstory. Aim ~700-950 chars: density wins.

## Build rules (HARD)
- Create/modify files ONLY with opencode write/edit tools, never heredoc/cat>. Every tracked file needs >=1 authored line from the recorded sessions.
- Two opencode sessions: S1 writes main.py fresh (rm any existing main.py first, forbid reading git history); S2 genuinely edits main.py (thinking_revised needs >=2 write/edit messages; tighten the recipe text per checklist, one defect per line).
- Every file present at recording start must get at least one line authored by the recorded agent (incl. .gitignore, CONTEXT.md).
- Verify locally: OUT_DIR=out python3 main.py && wc -c out/entry.txt (must be 1-1000).

## Implementation status
`main.py` writes the single "Golden Oat Panic Pan" recipe to `$OUT_DIR/entry.txt`; locally verified at 858 bytes with one trailing newline.
