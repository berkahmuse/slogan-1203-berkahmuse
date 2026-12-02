"""One-line slogan entry for make.fun.

Final: three parallel verbs -- prove, make, make -- so the brand
itself becomes the last beat of the rhythm. Agents, proof and USDC
all survive the cut; nothing generic is left to trim.
"""

import os

SLOGAN = "Agents prove it, make USDC, make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
