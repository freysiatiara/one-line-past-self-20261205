"""One Line to Your Past Self Before That Trade.

Writes exactly one line to the entry file and nothing else.
Standard library only. No network, no input, deterministic.
"""

import os

LINE = (
    "Don't buy it \u2014 in three hours that 'dip' is down 40% and "
    "you're explaining to your wife why the rent is in a coin named "
    "after a dog."
)


def resolve_output_path():
    """Pick the output path, preferring the environment's hints.

    Priority: ENTRY_OUTPUT, then OUTPUT_DIR / MAKEFUN_OUTPUT_DIR +
    "entry.txt", then /output/entry.txt when /output exists, then the
    directory holding this script. Never the current working directory.
    """
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct

    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    if os.path.isdir("/output"):
        return "/output/entry.txt"

    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.txt"
    )


def main():
    path = resolve_output_path()
    text = LINE
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
