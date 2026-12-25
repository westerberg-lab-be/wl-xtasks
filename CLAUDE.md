# CLAUDE.md

## When you change what this package needs, or where it runs

Update `wl.yaml` in this repository, then run:

    pip install git+https://github.com/westerberg-lab-be/wl-manifest.git && wl-check

`wl-check` reads only this repository's manifest and fails only on this
repository's faults. It never reads another package, and once installed it
never touches the network — the install is the only step that does.

`wl-manifest` is public, so it needs no credential. It is not on PyPI, and that
name is unclaimed, so `pip install wl-manifest` installs something else.

The moments that require an edit:

| You changed | Update |
|---|---|
| a dependency on software the lab does not write | `third_party` |
| a dependency on another `wl-*` package | `requires` |
| where this software is deployed | `runs_on` |
| what a developer needs in order to work on it | `builds_on` |
| the package's stage, or what it is doing now | `lifecycle`, `status` |

`requires` is the only place an edge between two lab packages is written down
where the other package can see it. The dependency itself lives in
`pyproject.toml`, which nothing outside your repository reads.

A pinned version needs a `why`. The constraint is recoverable from the code;
the reason it exists is not, and it is the only part a future reader cannot
reconstruct.

`wlo stack <machine-class>` builds a real workstation from `runs_on`,
`builds_on` and `third_party` across every package, so a wrong line here puts
wrong software on a real machine. One of the eight original manifests declared
tools its own specs said the repository does not use.

## Before you write a claim about another repository

Open that repository's own documents and read the passage you are relying on.

Every falsehood found while building the registry came from not doing this: a
status copied from a checkpoint that had gone stale, three tool dependencies
read out of a paragraph describing the manual process a tool replaces, a
quotation that appears in no source. A green test suite caught none of them.

## What the lab already learned

Other sessions have paid for lessons and built tools you may be about to rebuild.
**Before starting work in a domain**, run `wlo learn <topic>` (`wlo learn` alone
lists the topics) and read what it points to. How to get `wlo` is in the
paragraph below.

**When you pay for a lesson**, write it in this repository's learnings file, in
the same commit, and declare the file under `learnings:` in `wl.yaml`.
**When you copy a tool from another repository**, declare it under `tools:` with
`forked_from`, at the full sha you copied. **When you carry a fix into a fork, or
decide not to**, move `forked_from.commit` to the commit you reconciled with.
**When you fix a tool here**, `wlo forks` compares against `origin/main`, so it
shows nothing until the fix is there. Once the fix is on `origin/main`, run
`wlo forks --of <this slug>`; every fork listed under the tool you fixed needs
the fix carried, or a decision recorded by moving its `forked_from.commit`.

For anything beyond this repository — what a package is called elsewhere, what
a machine class needs, which `wl-*` names resolve to nothing — use a
`wl-orchestrator` checkout (`pip install -e ".[dev]"`, editable matters):

    wlo show <slug>     what a package is, and what it is called elsewhere
    wlo stack dws       what a workstation needs, and why
    wlo host <name>     what one machine needs, from wl-stack's hosts.yaml
    wlo reconcile       wl-* names in the lab's docs that resolve to nothing
    wlo check .         this repository's manifest, from an orchestrator checkout
    wlo dependents <s>  who breaks if <s> changes what it publishes
    wlo learn [topic]   what the lab already learned about a topic
    wlo forks [--of s]  copies of a tool that are behind their original

Its `docs/known-gaps.md` records what is known broken; `docs/superpowers/specs/`
holds the design and the reasoning.

## When a task's choice rests on the literature

Cite it by key from wl-xcon's library, `docs/references/library.bib` (for example
`[@levitt1971transformed]`), and give the decision an entry in wl-xcon's
`docs/references/decisions.md`; a choice that rests on the PI's word or a rule says so
there instead (the PI, 2026-10-08; wl-xcon's ADR-0010).

## Where things go

- `tasks/`: one task a file, in wl-xcon's task-definition format, exactly one `Task` each.
  A task here is the PI's, built with his serious input; wl-xcon's own reference tasks are
  engine fixtures and stay there.
- `stimuli/`: what a task's stimuli are, as plain data (JSON) a reader needs no wl-xcon code
  to read, each file's `source` naming where its numbers came from. A task reads its file by
  a path relative to its own file, never from the working directory.
- `parts/`: pieces several tasks share (the fixation point, the ring, the next-saccade answer), one
  file each, imported by the tasks that use them. A part's version is the hash of its file's bytes,
  and a run records the version of each part it used, so a change to a part is a change to every
  task that imports it.
- `paradigms/`: one paradigm a file, the group tasks are built on and recorded under (title,
  summary, description, designers); a task names its `home` paradigm. A paradigm's text is the
  PI's, so ask him for it rather than writing it.
- Config folders, `tasks/<task name>/<config name>.py`: a task's named starting points, one `Config`
  each (`standard.py` sets nothing). A config lists only the settings it sets and never a bounded
  or welfare-capped one (wl-xcon's `declarations.BOUNDED`); the console still edits every one.
- `tasks/<task name>/analysis.toml`: the task's base analyses, in wl-xgameover's declaration format
  (its `docs/schemas/declaration.json`; wl-xgameover's ask X1): the blocks its sessions are analyzed
  with, when each runs (`offline` in wl-xgameover, `online` in wl-xlivefeed, or `both`), the expectations
  a session is held to with each one's basis, and the flag settings. Data, read with `tomllib` and
  never imported, and outside the task's hash (`describe` reads only `*.py`), so a threshold moves
  no task or config version. Its expectations are the PI's to approve. `wlxgo check` checks it; it is
  on wl-xgameover's `main` since 2026-12-25, and no CI step here runs it yet.
- `designing.py`: `DESIGNING`, what has a design document and no file yet, so wl.works can show it
  before it is built; an entry leaves it in the commit that adds its file (check 7). Ideas live
  only in the PI's planner, never here.
- `tasks/index.json`: **generated, never edited by hand.** wl.works reads it. After any change to a
  task, part, paradigm, config or `designing.py`, regenerate and commit it with that change,
  always `--against` main's index at the merge-base, so every name main's index retired stays
  retired (a retired name is never reused; without `--against` the index writes `retired: []`):

      wlx describe . --references <wl-xcon>/docs/references/library.bib \
          --against <(git show "$(git merge-base HEAD origin/main)":tasks/index.json)

  and check it with the same command and `--check` (the same eight checks CI runs,
  `.github/workflows/index.yml`). Leave `--against` off only for the first index, when main
  holds none. CI reads wl-xcon `main`
  unpinned, so a wl-xcon change can leave the committed index stale with no change here: CI
  then prints a notice, not a failure, naming the places; regenerate and commit. A difference
  your own change caused fails the job.
- Event codes: wl-xcon's `tasks/allocation.py` until this repository publishes its own; a new
  code is added there, by name, before a task strobes it.
- **The fixation point, in every task** (the PI, 2026-11-16; wl-xcon's TSK-79): it has two looks,
  each a setting -- its *hold* look ("keep looking here") and its *act* look ("act now", or on a
  catch "keep holding"), shape, size, color and brightness each -- and **it stays on when the
  stimuli appear; it is never hidden as a go cue**. The go is an `Update` of the point to its act
  look (`tasks/popout_search.py`: a gray disc that hollows out to a ring), and the reaction time
  runs from it. wl-xcon warns a task that hides its fixation point at its go
  (`fixation-hidden-at-go`).
