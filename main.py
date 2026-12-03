"""Planet Earth v2.0 Patch Notes: one dry changelog line."""

TEXT = (
    "Planet Earth v2.0: fixed gravity, but Mondays remain a known issue "
    "and the oceans still leak plastic."
)

import os


def main() -> None:
    planet = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(planet, exist_ok=True)
    changelog = os.path.join(planet, "entry.txt")
    with open(changelog, "w", encoding="utf-8") as editor:
        editor.write(TEXT + "\n")


if __name__ == "__main__":
    main()
