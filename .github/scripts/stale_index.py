"""Whose fault is a stale tasks/index.json: the author's change, or only wl-xcon's?

Run by .github/workflows/index.yml when `wlx describe --check` fails on check 1 alone
(the committed index is not what a fresh `describe` writes). Four indexes go in:

  C_head    the committed index of the commit under test
  F_head    a fresh `describe` of that commit's library, by wl-xcon main today
  C_parent  the committed index of its parent (main's, or the previous commit on main)
  F_parent  a fresh `describe` of the parent's library, by wl-xcon main today

Every place C_head and F_head differ is the author's, unless the author touched neither
side of it: C_head and C_parent agree there (the author left the committed value alone)
and F_head and F_parent agree there (the author's change did not move what wl-xcon
writes). Then the difference was already there before the change, and only wl-xcon
moved it. Exit 0 and a notice for that; exit 1 and the places for any other.

First, and before any of that, the committed index must keep every `retired` entry the
base's committed index holds: a retired name is never reused, and an index regenerated
without `--against` the base's writes `retired: []` and forgets them. Exit 1, naming each.
"""

from __future__ import annotations

import json
import sys


def flatten(node, path=()):
    """Every leaf as {path: value}. A list of objects is keyed by each one's name, else its
    file, so an entry added or removed in the middle does not shift the others."""
    if isinstance(node, dict):
        out = {}
        for key, value in node.items():
            out.update(flatten(value, path + (key,)))
        return out or {path: {}}
    if isinstance(node, list):
        if not node:
            return {path: []}
        keyed = None
        if all(isinstance(item, dict) for item in node):
            for field in ("name", "file"):
                names = [item.get(field) for item in node]
                if all(isinstance(n, str) for n in names) and len(set(names)) == len(names):
                    keyed = names
                    break
        out = {}
        for position, item in enumerate(node):
            label = keyed[position] if keyed else position
            out.update(flatten(item, path + (f"[{label}]",)))
        return out
    return {path: node}


#: The command that regenerates the index from the library at the root of a checkout:
#: always `--against` the base's committed index (main's, at the merge-base), so the names
#: it retired stay retired. Leave `--against` off only for the first index, when main holds
#: none.
REGENERATE = ("wlx describe . --references <wl-xcon>/docs/references/library.bib "
              "--against <(git show \"$(git merge-base HEAD origin/main)\":tasks/index.json)")


def _retired_key(entry) -> tuple:
    if not isinstance(entry, dict):
        return (repr(entry),)
    return entry.get("level"), entry.get("name"), entry.get("task", "")


def dropped_retired(c_head, c_parent) -> list:
    """Each `retired` entry of the base's committed index (`c_parent`) that the committed
    index under test (`c_head`) does not hold, by level, name and (a config's) task."""
    kept = {_retired_key(entry) for entry in c_head.get("retired", [])}
    return [entry for entry in c_parent.get("retired", []) if _retired_key(entry) not in kept]


def differing(a: dict, b: dict) -> set:
    missing = object()
    return {p for p in a.keys() | b.keys() if a.get(p, missing) != b.get(p, missing)}


def classify(c_head, f_head, c_parent, f_parent):
    """(author's, wl-xcon's) differing places, as sorted lists of path strings."""
    ch, fh, cp, fp = (flatten(x) for x in (c_head, f_head, c_parent, f_parent))
    missing = object()
    mine, theirs = [], []
    for p in sorted(differing(ch, fh), key=str):
        untouched = (ch.get(p, missing) == cp.get(p, missing)
                     and fh.get(p, missing) == fp.get(p, missing))
        (theirs if untouched else mine).append("/".join(map(str, p)))
    return mine, theirs


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print("usage: stale_index.py C_HEAD F_HEAD C_PARENT F_PARENT", file=sys.stderr)
        return 2
    loaded = []
    for path in argv[1:]:
        with open(path, encoding="utf-8") as handle:
            loaded.append(json.load(handle))
    dropped = dropped_retired(loaded[0], loaded[2])
    if dropped:
        print(f"The committed index drops {len(dropped)} retired name(s) the base's index "
              "holds, so they could be reused: it was regenerated without --against the base's "
              f"index. Regenerate with `{REGENERATE}` and commit it:")
        for entry in dropped[:40]:
            print(f"  retired: {json.dumps(entry, sort_keys=True)}")
        return 1
    mine, theirs = classify(*loaded)
    if mine:
        print("The committed index differs from a fresh one where this change reached "
              f"({len(mine)} place(s)); regenerate it with `{REGENERATE}` and commit it:")
        for place in mine[:40]:
            print(f"  {place}")
        if len(mine) > 40:
            print(f"  ... and {len(mine) - 40} more")
        return 1
    if theirs:
        print(f"::notice title=tasks/index.json is stale by wl-xcon's doing::wl-xcon main now "
              f"writes {len(theirs)} place(s) of the index differently, and this change did "
              f"not touch them. Not a failure. Regenerate with `{REGENERATE}` and commit.")
        for place in theirs[:40]:
            print(f"  wl-xcon only: {place}")
        return 0
    # check 1 failed, yet no place differs: the text differs (formatting, encoding), which
    # only a hand edit or another tool writes. Never wl-xcon's doing.
    print("The committed index holds the same content as a fresh one but not the same text; "
          f"regenerate it with `{REGENERATE}`, never by hand.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
