"""Cold brew concentrate recipe entry for make.fun.

Writes the final recipe text (no trailing newline) to entry.txt in
MAKEFUN_OUTPUT_DIR when set, and to /output/entry.txt.
"""

import os

ENTRY = (
    "Grind 100g coffee coarse like raw sugar. Add 800g filtered water (1:8) "
    "in jar, stir once. Steep 18h at 20C. Paper-filter: trapped fines mean "
    "no bitter mud. Dilute 1:1 with water."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")

    written = 0
    last_error = None
    for path in dict.fromkeys(targets):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            written += 1
        except OSError as exc:  # keep trying the other target
            last_error = exc
    if written == 0 and last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
