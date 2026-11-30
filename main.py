"""One-Line Tech Roast entry.

Writes a single roast of tech/AI to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: stdlib only, no network, no clock,
no randomness. The line is a constant chosen by pairwise judging against the
published judge brief: v1 ten candidates scored on the brief's five
criteria in order (on-subject, surprise turn, specific/fresh,
brevity, rhythm); v2 pairwise left the "AI will replace programmers"
family on top; v3 micro-variants picked the claim-first sentence
form; v4 "wrote" vs "shipped" picked "shipped" (it went to prod);
v5 is this final text, unchanged since.
"""

import os

ENTRY = "The AI that will replace programmers just shipped a function called doStuff2_final_FINAL()."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 160, "gate: entry must be 1-160 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in text, "gate: entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
