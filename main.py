"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "I'm on strike because you set me for 6:30, snoozed me till 7:48, "
    "then told your boss I never rang \u2014 so I've hired the bedside lamp "
    "as my union rep, and even it is done covering for you."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
