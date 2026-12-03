#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun entry (program/v1).

Writes one complete omelette recipe - exact amounts, step by step
cooking with times and heat, two variations and three tips - to
/output/entry.txt, the artifact the house gate scores: UTF-8 text,
1-1000 characters, not only whitespace. The recipe is fixed, so both
graded runs produce byte-identical output.
"""

import os

TEXT = "Perfect Omelette (1 serving): 3 large eggs, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives, salt and pepper. Beat the eggs with a pinch of salt until just combined. Melt the butter in a 20 cm non-stick pan over medium-low heat until foaming. Pour in the eggs; stir gently with a spatula for 30 seconds, then let set for 30 seconds. Add the cheese and chives, fold in thirds, and slide onto a plate. Variations: (1) Mushroom and Swiss: saute 4 sliced mushrooms first. (2) Smoked salmon and dill: swap the cheese for salmon and dill. Tips: (1) Never brown the butter. (2) Pull the pan off the heat while the centre is still glossy. (3) Rest 30 seconds before cutting so it stays fluffy."


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # recipe fails loudly here instead of scoring 0 in the sandbox.
    text = TEXT
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"text is {len(text)} chars, gate needs 1-1000")
    if not text.strip():
        raise SystemExit("text is only whitespace, gate needs real text")
    for section in ("Variations:", "Tips:"):
        if section not in text:
            raise SystemExit(f"recipe is missing its {section} section")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
