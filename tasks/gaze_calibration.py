"""**Gaze calibration**: one dot, held, per trial, the task the session-start eye calibration plays.

Designed with the PI on 2026-12-12 (wl-xcon's
`docs/superpowers/specs/2026-12-12-eye-calibration-block-design.md`). What it plays is wl-xcon's own
`tasks/calibration.py`, settings, states and reward unchanged; this file adds what a library task
declares: its title, its designer, its paradigm and **its code, 101**, which each session-start
block strobes, so wl-xpreproc knows the block for a calibration
(`contracts.events.GAZE_CALIBRATION_TASK_CODE`). wl-xcon's
`tests/test_calibration_session.py` holds the two files to one another, so a change to one is made
in both.

**The rig's own block of dots plays it** (wl-xcon's `calblock.Chooser`), not this file's schedule:
which dot is next, its place and the first dot's wider window are the block's. This file says what a
trial is: a dot shown, a window to look into, a hold, and its reward. Nothing here fits a map.

**A person may accept a hold by key** (`ByHand`): in either state the press ends the trial
`CORRECT` and pays, so a first session can start with no map, and `lost_for` gives a lost signal
the time to press it. **It pays its own size**, `reward_calibration`, half the correct-trial reward
where an animal's limits start it and never moved by a change to it; a run is refused before it
starts where the animal's limits lack it.

For direct view, over its ±15° region. The stereoscope's calibration, a grid to each eye, is not
written (wl-xcon's XC-005).
"""

from wl_xcon.photometry import Gray
from wl_xcon.task import (
    After,
    ByHand,
    Disc,
    Entered,
    Exited,
    Hold,
    Mark,
    On,
    Outcome,
    P,
    Param,
    Reward,
    Show,
    State,
    Stimulus,
    CLEAR_CUT,
    CRITERION,
    EASIER,
    HARDER,
    NEITHER,
    NO_CHOICE,
    NOT_DIFFICULTY,
    STIMULUS,
    Meaning,
    OWED,
    ANIMAL,
    Counting,
    ReactionTime,
    Rewards,
    Size,
    Task,
    Tolerances,
    Trial,
    Window,
)

#: Why a hold keeps a highest: the state it is held in ends at a fixed 10 s, so a longer hold
#: cannot finish (the engine C2a plan's O2; `hold-cut-short`).
HOLD_WHY_10 = "the state ends at 10 s, so a longer hold cannot finish"

#: **What a hold pays**, from its own bounded entry (the design's §11), and what the key pays too.
PAID = [Mark(4110), Reward("reward_calibration")]

TARGET = Stimulus(
    "cal_target", at=(P("target_x"), P("target_y")),
    looks=Disc(size=P("target_size"), color=Gray(P("target_luminance"))),
)

calibration = Trial(
    start="await_fix",
    view="direct",
    # Its counting table (the engine C2a plan's Appendix B, item 10): a target is up from the
    # trial's first frame, in `await_fix`, and one the animal broke on is owed, shown again: every
    # target is fitted.
    counting=Counting(after_stimulus=OWED, appears="await_fix"),
    # **A lost signal ends the trial after `lost_for`** (§13: 2 s, "time to press the key"), not the
    # 50 ms placeholder every other task has: a dot the tracker cannot see still pays by key.
    tolerances=Tolerances(tracker_lost=P("lost_for")),
    windows=[
        Window(
            "cal",
            at=(P("target_x"), P("target_y")),
            radius=P("cal_window"),
            on="cal_target",
        )
    ],
    params=[
        # No range (the PI, 2026-11-16, "Hard limits only where impossible"): a target off
        # the field is refused where it is set, and one past direct view's calibration region
        # (±15°, direct-view spec §6) is warned of as extrapolation, not held by a guess.
        Param("target_x", unit="deg"),
        Param("target_y", unit="deg"),
        # Wider than an ordinary fixation window. A calibration window has to admit
        # gaze that is *wrong by the amount calibration is about to correct*; sized
        # for a good map it would reject every fixation on the uncalibrated animal
        # it exists to measure. 4° (§13, EYE-11); the first dot's 8° is the block's.
        Param("cal_window", unit="deg", start=4.0),
        # The time to look at the dot (§13: 4 s, a call; it had no start, XC-183).
        Param("fix_acquisition", unit="s", low=0.0, start=4.0),
        # 0.6 s (§13, the PI; [@ressmeyer2026openirisdpi], §2.4: held for 600 ms).
        Param("cal_hold", unit="s", low=0.0, high=10.0, start=0.6, why=HOLD_WHY_10),
        # The dot's size (§13: 0.3°, as it was fixed in this file; EYE-11).
        Param("target_size", unit="deg", low=0.0, start=0.3),
        # How long the tracker may lose the eye before the trial ends `TRACKER_LOST` (§13: 2 s, a
        # call, time to press the key): this task's `Tolerances.tracker_lost`.
        Param("lost_for", unit="s", low=0.0, start=2.0),
        # Absolute luminance, D65 white (the PI, 2026-10-07: "Absolute cd/m²", starting
        # at "40 cd/m²"). Bounded at 80, the default calibration's white (the sRGB
        # standard's), until a measured calibration and V9's brightness cap say otherwise
        # (engine spec §7.1, §7.7).
        Param("target_luminance", unit="cd/m2", low=0.0, high=80.0, start=40.0,
              why="white on the default calibration, the published sRGB 80 cd/m² (COL-29)"),
    ],
    states=[
        State(
            "await_fix",
            enter=[Show(TARGET), Mark(4105)],
            go=[
                # **Accepted by key** (§3), the dot up: correct, and paid as a hold is. No 4106:
                # nothing was held.
                On(ByHand(), Outcome.CORRECT, do=PAID),
                On(Entered("cal"), "hold"),
                On(After(P("fix_acquisition")), Outcome.NO_FIXATION, do=[Mark(4100)]),
            ],
        ),
        State(
            "hold",
            go=[
                On(ByHand(), Outcome.CORRECT, do=PAID),
                On(Hold("cal", P("cal_hold")), Outcome.CORRECT, do=[Mark(4106), *PAID]),
                On(Exited("cal"), Outcome.FIXATION_BREAK, do=[Mark(4101)]),
                # Bounded even though the two guards above are exhaustive in
                # practice, for the reason `fixation_detection` gives: check 4
                # refuses a state that could wait forever, and "in practice" is the
                # reasoning that produced the S1 bake-off's unbounded hold. 10 s,
                # longer than any legal `cal_hold`, so a hold in progress is never cut
                # off (the engine C2a plan), and no longer than `fix_acquisition`'s
                # highest, which bounded it before.
                On(After(10.0), Outcome.NO_FIXATION),
            ],
        ),
    ],
)


#: The task. Its reaction time is the latency to acquire the dot, and it offers no choice. A dot's
#: place is the block's, so `target_x` and `target_y` have no start.
TASK = Task(
    name="gaze_calibration",
    title="Gaze calibration",
    designed_by=("Jake Westerberg",),
    design_documents=(
        "wl-xcon:docs/superpowers/specs/2026-12-12-eye-calibration-block-design.md",
    ),
    code=101,
    home="calibration",
    structures={"calibration": calibration},
    default="calibration",
    reaction_time=ReactionTime(
        state="await_fix",
        to=("hold",),
        note=(
            "from entering await_fix, the frame the calibration target is commanded, to gaze "
            "entering its window: the latency to acquire it"
        ),
    ),
    choice=NO_CHOICE,
    # The one size it pays, the animal's own (the design's §11), with no rule to pick another.
    rewards=Rewards(ANIMAL, (Size("reward_calibration"),), "reward_calibration"),
    meanings={
        "cal_window": Meaning(CLEAR_CUT, CRITERION, raising=EASIER),
        "cal_hold": Meaning(CLEAR_CUT, CRITERION, raising=HARDER),
        # The block's Task 7 (the design's §13): the builder's, not confirmed by the PI one by one.
        "target_size": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "the dot's size: what the animal looks at, while the hold is judged by the window")),
        "lost_for": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how long the tracker may lose the eye before the trial ends, time for a person to "
            "press the key: it judges the rig, not the animal")),
    },
    # The rig fixes the head, which has no tracking there (the PI, 2026-10-11: "kiosk will be head
    # free, in the rig will be head fixed. we do not have head tracking in the rig"; the engine C1
    # plan's Appendix B, item 31): a warning in any session not declared head-fixed (`RIG_FIXED`).
    needs_fixed_head=True,
)
