"""**Calibration**, a paradigm of this library: its declaration, which runs nothing.

It groups the tasks an animal performs so the rig can be read, not to answer a question about the
animal: the gaze calibration first (`tasks/gaze_calibration.py`), which fits the map from the eye
tracker's signal to degrees.

Its title and its one line, the summary and the description alike, are approved by the PI as written
(2026-12-23): every library task names a home paradigm (wl-xcon's
`docs/superpowers/specs/2026-12-02-paradigms-design.md`, §5.2 and §5.6's check 3), and his planner
holds none for calibration. `knowledge` and `design_considerations` start empty, until written.
"""

from wl_xcon.library import Paradigm

#: Its one line.
SHARED = "Look at a dot at a known place and hold, so the eye tracker's signal can be read as gaze."

PARADIGM = Paradigm(
    name="calibration",
    title="Calibration",
    summary=SHARED,
    description=SHARED,
    designed_by=("Jake Westerberg",),
)
