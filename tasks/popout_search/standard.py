"""**The pop-out's Standard config**: the pop-out as designed, every setting at the task's own start.

A config is a named set of starting values for one task, picked on the console at a run's start
(wl-xcon's `docs/superpowers/specs/2026-12-02-paradigms-design.md`, §5.2 and §5.8); this folder is
named by the task's declared name, `popout_search`, so renaming its file orphans nothing. This one is
the PI's planner's *Standard* config of the pop-out (§5.12, step 3). It sets nothing, so a run
started from it starts as a run started from no config does, and the run's record says it started
from this one.
"""

from wl_xcon.library import Config

CONFIG = Config(
    name="standard",
    task="popout_search",
    title="Standard",
    purpose="The pop-out as designed: every setting starts at the task's own start.",
    designed_by=("Jake Westerberg",),
    settings={},
)
