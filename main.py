"""Emit the house keys' excuse for locking themselves inside.

The entry is a single sentence, written as UTF-8 with a trailing
newline. The preferred destination is ``/output/entry.txt``; when that
directory cannot be created (for example in a plain checkout), the
sentence lands in ``./output/entry.txt`` instead.
"""

from pathlib import Path

# The keys' grievance, in their own words: used to pry open a paint
# can and demoted to "basically a screwdriver", they retired to the
# kitchen counter rather than coming along.
ENTRY = (
    "I didn't lock myself in; I retired to the kitchen counter after "
    "you used me to open a paint can and called me "
    "'basically a screwdriver.'"
)


def write_entry() -> Path:
    """Write the sentence to the first writable output directory."""
    last_error: OSError | None = None
    for root in (Path("/output"), Path("output")):
        try:
            root.mkdir(parents=True, exist_ok=True)
            target = root / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError as error:  # read-only mount, plain checkout, ...
            last_error = error
    raise OSError("no writable output directory") from last_error


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
