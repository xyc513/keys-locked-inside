"""Emit the house keys' excuse for locking themselves inside.

The entry is a single sentence, written as UTF-8 bytes with one
trailing newline (137 bytes in total). Destinations are tried in
order -- ``/output/entry.txt``, then ``./output/entry.txt``, then
``./entry.txt`` -- so the sentence still lands somewhere sensible
in a plain checkout where ``/output`` cannot be created or written.

The joke is a grievance, not an accident: like a little hammer that
has quietly kept score of every misuse, the keys did not get locked
in at all. After being used as a paint-can opener and demoted to
"basically a screwdriver", they simply retired to the kitchen
counter and declined to come along.
"""

from pathlib import Path

# The keys' grievance, in their own words. The accumulated
# resentment -- the little-hammer score-keeping -- is the point:
# one paint can too many, plus the insult of being called
# "basically a screwdriver", and a trusted tool quietly resigns.
# "Retired" (not "forgotten", not "locked in") is what makes the
# excuse an excuse -- the keys chose the kitchen counter.
ENTRY = (
    "I didn't lock myself in; I retired to the kitchen counter after "
    "you used me to open a paint can and called me "
    "'basically a screwdriver.'"
)

# Exact payload: the 136-character sentence plus one newline.
# Writing bytes (not text) keeps the size at 137 on every platform,
# with no newline translation sneaking in extra bytes.
PAYLOAD = (ENTRY + "\n").encode("utf-8")

# Stepwise fallback, most preferred first. The last resort is the
# working directory itself, which exists even when neither output
# directory can be created.
CANDIDATE_ROOTS = (Path("/output"), Path("output"), Path("."))


def write_entry() -> Path:
    """Write the sentence to the first destination that accepts it.

    Each candidate is tried independently: a root that cannot be
    created, turns out not to be a directory, or rejects the write
    (read-only mount, permission error, a stray file in the way)
    falls through to the next one instead of aborting the run.
    The written file is size-checked before success is reported,
    so a truncated write also triggers the next fallback.
    """
    errors: list[str] = []
    for root in CANDIDATE_ROOTS:
        target = root / "entry.txt"
        try:
            root.mkdir(parents=True, exist_ok=True)
            if not root.is_dir():
                raise NotADirectoryError(f"{root} is not a directory")
            target.write_bytes(PAYLOAD)
            if target.stat().st_size != len(PAYLOAD):
                raise OSError(
                    f"{target} has {target.stat().st_size} bytes, "
                    f"expected {len(PAYLOAD)}"
                )
            return target
        except OSError as error:
            errors.append(f"{target}: {error}")
    raise OSError(
        "no writable destination for entry.txt (" + "; ".join(errors) + ")"
    )


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
