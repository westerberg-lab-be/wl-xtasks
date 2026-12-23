# wl-xtasks

The experiment task library: the behavioural tasks animals perform, on the recording rigs and on wl-xarcade's cage-side kiosk, written in wl-xcon's task-definition format, plus the event-code allocation needed to interpret their output. wl-preproc decodes those codes; wl-works renders a page per task. wl-juicer delivers the rewards these tasks command.

Named `wl-exptasks` until 2026-09-28, `wl-mllib` before that until 2026-09-26. "ml" was MonkeyLogic, which the lab does not run (wl-xcon ADR-0005). The old names, and the earlier `wl-bhvtasks`, `wl-bhveval` and `wl-bhvtask`, still resolve here through the registry's aliases, and GitHub redirects the old URLs.

## Layout

- `tasks/` holds the tasks, one Python file each in wl-xcon's task-definition format, each defining exactly one `Task`. wl-xcon reads a task by its path (`wlx check`, `wlx review`, `wlx run`) until its library pull exists (wl-xcon's XC-150), and tests it in `tests/test_popout_search.py` through a checkout of this repository. The first is `tasks/popout_search.py`, the pop-out search, designed with the PI on 2026-11-07 (wl-xcon's `docs/superpowers/specs/2026-11-07-popout-search-design.md`). `tasks/gaze_calibration.py`, code 101, is the task the rig's session-start eye calibration plays, designed with the PI on 2026-12-12 (wl-xcon's `docs/superpowers/specs/2026-12-12-eye-calibration-block-design.md`); it plays as wl-xcon's own `tasks/calibration.py`, and wl-xcon's `tests/test_calibration_session.py` holds the two together.
- `parts/` holds the shared parts a task imports, `from parts.<name> import ...`, one file each: the fixation point and its two looks (`fixation.py`), the ring of discs with its layouts and target place (`ring.py`) and the next saccade's answer (`next_saccade.py`), moved from the pop-out unchanged (wl-xcon's `docs/superpowers/specs/2026-12-02-paradigms-design.md`, §5.12). A part brings its settings, which a task splices into its own; wl-xcon reads each part from its source at every load and records it by the SHA-256 of its bytes.
- `paradigms/` holds the paradigms, one file each, `paradigms/<name>.py`, defining exactly one `Paradigm`: a group of tasks, its title, summary, description, knowledge and design considerations, and nothing a task runs. Each task names one home paradigm (`home`) and may be also in others (`also_in`). The first is `paradigms/search_and_attention.py`, the pop-out's home. `paradigms/calibration.py` is the gaze calibration's, its text a draft until the PI approves it.
- `tasks/<task name>/` holds a task's configs, one file each, `tasks/<task name>/<config name>.py`, defining exactly one `Config`: a named set of starting values a trainer picks on the console at a run's start. The folder is named by the task's declared name, not its file. The first is `tasks/popout_search/standard.py`, the pop-out as designed.
- `designing.py` lists, as `DESIGNING`, each paradigm, task or config with a design document and no file yet.
- `tasks/index.json` describes the whole library for wl.works: written by wl-xcon's `wlx describe . --references <wl-xcon>/docs/references/library.bib --against <(git show "$(git merge-base HEAD origin/main)":tasks/index.json)` (always against main's index, so the names it retired stay retired), never edited by hand, and checked by the same command with `--check` (wl-xcon's `docs/superpowers/specs/2026-12-02-paradigms-design.md`, §5.5 and §5.6).
- `stimuli/` holds what a task's stimuli are, as plain data that needs no wl-xcon code to read. `stimuli/isohue.json` is four colors held equal in macaque cone luminance, from wl-style's isohue spectrum; its `source` says where each number came from. A task reads its file by a path relative to its own, and the rig computes each color's drive values on its measured panel.
- The event codes the tasks strobe are wl-xcon's `tasks/allocation.py`'s until this repository publishes its own allocation (`task-event-vocabulary` in `wl.yaml`).

## License

Apache-2.0 — see `LICENSE`. Copyright 2026 Jacob A. Westerberg.

Apache-2.0 applied 2026-09-05, matching the rest of the `wl-*` family. ADR-0007 in
`wl-xcon` plans to move its `tasks/` and event allocation here, and that move
is only legal because both sides are permissively licensed.
