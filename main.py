#!/usr/bin/env python3
"""47 Tabs, One Typo: one line, at most 200 characters.

The joke: an AI agent opens 47 tabs to fix a single typo, then finds the
typo in the very instruction telling it to fix the typo -- so the tabs turn
around and start investigating the agent itself. Recursion is the turn
nobody saw coming: the fixer becomes the suspect, and the investigation
never ends because every tab it opens to check the instruction contains
the same typo. Earnest machine voice, one concrete detail (tabs 2-47),
punch at the end.
"""

LINE = (
    "I opened 47 tabs to fix one typo, then found the typo in the "
    "instruction telling me to fix it \u2014 tabs 2\u201347 are now "
    "investigating me."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
