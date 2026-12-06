"""Pop-out search: look to the one disc whose color differs. The lab's first training task.

Designed with the PI on 2026-11-07 (wl-xcon's
`docs/superpowers/specs/2026-11-07-popout-search-design.md`, §3; every number below marked "the
PI's" is his from there), and **revised after his try-out of the demo** on 2026-11-16 (wl-xcon's
`docs/superpowers/specs/2026-11-16-popout-revision-design.md`, approved that day, "Approve both";
§ numbers below without a design named are the first design's). An animal that already fixates
reliably learns to look to the odd one of a ring of discs, by its color alone.

**The trial** (§3.1, as revised, the revision's §3). The fixation point comes on after the gap
between trials, in its *hold* look, a gray disc; the animal looks to it within 2.0 s and holds it,
for a wait drawn each trial non-aging from 0.75 to 1.25 s, the PI's published foreperiod
[@westerberg2020priming]. Then the discs come on, **and the fixation point stays on**. After
`go_delay` it takes its *act* look, a gray ring of the same size ("Hollows out"): **that is the
go**, and the reaction time runs from it. `go_delay` starts at 0, so the discs and the go are one
frame, the reaction-time version (the PI: "option 1 [array on and dot changes together]"); above 0
it is the delayed-saccade version, and leaving the fixation point in the delay is an early saccade.
**The next saccade from fixation answers** ("anything other than looking at the target with the
next saccade from fix to the target is an error"): landing on the odd one and holding it 0.3 s is
correct and pays one reward; landing on another disc, landing on empty space or leaving the odd one
before its 0.3 s are errors, and so is leaving the fixation point before the go (an early saccade).
Each error blanks the screen for 2.0 s, no reward, and the trial keeps its own outcome. No saccade
within 1.0 s of the go is no response. A trial starts with 1.0 s of blank screen, the time between
trials.

**The fixation rule, the lab's for every task** (the PI, 2026-11-16; wl-xcon's TSK-79): "we should
have a fix color that indicates that the monkey should be looking at fixation, eg, a gray fix dot.
then when the monkey should "act" (or in the case of a catch, maintain fix), the fix dot changes in
some way". The point has two looks, each a setting -- its shape (a disc, a ring, a square), its
size, its ring's hole, its hue, its saturation and its brightness -- and it is never hidden as a go
cue. Each look's color is one of the four colors below at its own saturation, which starts at 0,
the set's gray at the point's brightness.

**Special trials** (the revision's §4; the PI: "A percentage per kind"). Each trial is drawn normal
or special between trials, each kind at its own percentage, 0 to start: **target absent**, every
disc in the distractor color; **odd one's place empty**, the distractors with the odd one's place
left empty; **a distractor alone**, one disc in the distractor color; three catches, where the right
answer is to keep looking at the fixation point for `catch_hold` after the go, paid as a correct
trial is, and looking away is an error with the timeout ("An error, counted"). The fourth, **the
odd one alone**, is a probe, scored as a search. A special trial follows its stage -- its pairing,
its set size the stage's -- counts in the stage's bars, and never steps a staircase ("Only normal
trials move it").

**The stages** (§3.3), the plan `training`: **Alone**, the odd one alone on the ring; **Fade-in**,
four discs, the three distractors climbing from faint to the odd one's brightness on a staircase;
**Crowd**, every disc at full, **at one number of discs**, `set_size`, a console setting (8 to
start). **No staircase steps the number of discs** (the PI, 2026-12-06, on the pop-out's base
analyses: "the staircase should not be used for crowding the array"; Crowd shows one count "unless
there is a task that has random array sizing"); until then Crowd stepped from 4 discs up to 12. In
Fade-in a staircase steps three right harder, one wrong easier [@levitt1971transformed] (wl-xcon's
TSK-32, TSK-33); between stages the rig suggests a move and the trainer confirms or holds it: up at
75% right of the last 50 answers at the stage's hardest step (the PI, 2026-12-06: "change to 75%",
from his 80% of 2026-11-07), back below 50% of the last 50 (TSK-72). **The full task** (the
revision's §5) is Crowd with all 12 discs and the distractors at full, from every pairing.

**The colors** (§3.2): wl-style's isoluminant blue, purple and red and the PI's green, held equal
in macaque cone luminance at 15 cd/m² (`stimuli/isohue.json`, plain data; wl-xcon's COL-37). On
each trial one is the odd one and another fills the distractors, drawn from the pairings the
trainer has pooled; the pool starts small and widens when the rig suggests it and the trainer
picks (TSK-73).

**Every number is a setting the trainer may change in the console** (the PI, 2026-11-07: "i
mean, everything should be adjustable in the console, no?"; wl-xcon's TSK-75): each starts at the
PI's value, and a number stays fixed only with its reason written beside it. The bounds on the
engine's own waits are settings too since the revision (§3: "The fixed 0.3 s landing bound ... and
the other fixed bounds in the task file become settings"), and so are the blink and tracker-loss
graces (the PI, 2026-11-16, "Yes, a setting"). The stages' own
values (one disc in Alone, four in Fade-in, the distractors at full in Crowd) are conditions'
values, which a person's live value overrides like any other. **Each setting names its section**
of the console's Task parameters tab, or of its Training tab (wl-xcon's console settings design,
§7; the PI, 2026-11-16, "The task file names it"), and **declares a limit only where a value
cannot be, or where wl-xcon's checks need one**, each with its reason (§4; the PI, 2026-11-16,
"Hard limits only where impossible"): what crowds or overlaps at the values set is warned of
where they are set, not capped here. **Each setting carries its plain name and one sentence saying
what it is**, every count and share is a whole number, the bars and the distractors' brightness
fractions are percents (the PI, 2026-11-19), and the bars, the staircases and the special trials
read as four rules, each one box with one Apply (wl-xcon's console interface design,
goals 5, 6 and 8; the PI, 2026-11-19: "descriptions are too long ... what are pairings? for
necessary whole numbers (set size), there should not be a decimal option for entry", and "One box
after Timing").

**Revised after the PI's try-out of the setting drawings** on 2026-11-27 (wl-xcon's
`docs/superpowers/specs/2026-11-27-drawings-tryout-revision-design.md`, approved that day, "Go
ahead", and his answers of 2026-11-28 in the UI; wl-xcon's TSK-81). Of his six asks -- general
names, two array settings, twin settings, an Explanations switch, a collapsible Log, and the
pairings redrawn as a color is chosen -- the first three are this file's: **the labels and help
say "target"** where they said "odd disc" or "odd one" ("Rename in the task"), the setting names
kept, since the record and the console key on them; **"Array layouts"** (`array_rotation`) is
where the ring's first disc sits, a person setting a list of turns on its card, and it **starts as
the whole circle, drawn each trial as before** (the PI's answer of 2026-11-28 on the revision's
review, "Whole circle to start", which takes back his answer 1's fixed turn 0°: the ring turns
anywhere each trial until he sets a list, 0 and 45 say); **"Target position"** is two settings
read by every ring of `set_size` discs (wl-xcon's `Array.place`, TSK-82), "any", the target placed
each trial among the ring's own discs with equal chance, or a chosen position, one past the ring
falling back to "any" with a warning (the PI's answer 2) and every position allowed (his answer
4), the lone kinds' one disc its place 0; and **"Target
brightness"** (`target_fraction`) twins "Distractor brightness", each a percent of "Color
brightness", 100% to start, the Fade-in staircase still stepping the distractors'. The twins
audited (the PI's rule: "target/distractor settings should always have the equivalent setting for
the other"): the colors, the brightnesses and the two alone kinds are pairs; the target's hold and
its bound have none, a look landing on a distractor being an error at once (his answer 3); the two
catches are two kinds, not twins; and the target's position has none, the distractors filling
every other place.

Positions and sizes are degrees of visual angle at their place (the PI, 2026-10-19). Its event
codes are wl-xcon's `tasks/allocation.py`'s, until this repository publishes one.
"""

from pathlib import Path

from wl_xcon.photometry import ColorSet, ColorSetLight
from wl_xcon.task import (
    BACKGROUND,
    CLEAR_CUT,
    CRITERION,
    EASIER,
    EXPECTED,
    FRESH,
    HARDER,
    NEITHER,
    NOT_DIFFICULTY,
    SAME,
    SPENT,
    STIMULUS,
    After,
    Blank,
    Block,
    ByCriterion,
    Choice,
    Condition,
    Counting,
    Disc,
    Entered,
    Exited,
    FullTask,
    Group,
    Hide,
    Hold,
    Mark,
    Meaning,
    NonAging,
    ObjectWindows,
    On,
    Outcome,
    P,
    Param,
    Plan,
    Pool,
    ReactionTime,
    Reward,
    Show,
    Special,
    Staircase,
    State,
    Steps,
    Stimulus,
    Task,
    Tolerances,
    Trial,
    Uniform,
    Update,
    Window,
)

from parts.fixation import FIX, FIXATION_PARAMS, WHITE
from parts.next_saccade import (
    ANSWER_BOUNDS,
    ANSWER_TIMES,
    BLANK,
    OUTCOME_NO_RESPONSE,
    REWARD_COMMANDED,
    SEARCHED,
    TIMEOUT_ON,
    timeout_state,
)
from parts.ring import RING_PARAMS, ring

#: **The four colors** (§3.2), as plain data beside this repository's tasks: what each color is,
#: read by a path relative to this file; the rig computes each one's drive on its measured panel.
ISOHUE = ColorSet.load(Path(__file__).resolve().parents[1] / "stimuli" / "isohue.json")
#: Their names, in the file's order: blue, purple, red, green.
COLORS = tuple(ISOHUE.colors)

#: The target, the odd one: a `disc_size` disc (1° to start) at `target_fraction` of the set's
#: luminance at full, `color_luminance` (15 cd/m² to start, the file's own): at full to start, as
#: it was before "Target brightness" was its own setting (the drawings' try-out revision).
ODD = {
    color: Disc(size=P("disc_size"),
                color=ColorSetLight(ISOHUE, color, fraction=P("target_fraction"),
                                    luminance=P("color_luminance")))
    for color in COLORS
}
#: A distractor: a disc as large at `distractor_fraction` of the set's luminance at full, faint to
#: full in Fade-in, full in Crowd.
AMONG = {
    color: Disc(size=P("disc_size"),
                color=ColorSetLight(ISOHUE, color, fraction=P("distractor_fraction"),
                                    luminance=P("color_luminance")))
    for color in COLORS
}

#: **The twelve ordered pairings, the odd one's color first** (§3.2, "A pool of four"), in the
#: colors' order: blue among purple, red, green; purple among blue, red, green; red among blue,
#: purple, green; green among blue, purple, red. The pool's value is the sum of the numbers of
#: those it holds, 1, 2, 4 ... 2048 in this order (wl-xcon's `task.Pool`).
POOL = Pool(
    "pairings",
    tuple((ODD[odd], AMONG[among]) for odd in COLORS for among in COLORS if among != odd),
    odd="odd_color",
    distractor="distractor_color",
)
#: **The pool a run starts with where the trainer picks none**: blue among red and red among blue,
#: the two colors the PI first named ("the isoluminate bluish color and redish color"), so from the
#: first trial the odd one is not always the same color. The trainer picks at the run's start
#: (§3.6).
FIRST_PAIRINGS = POOL.number([(ODD["blue"], AMONG["red"]), (ODD["red"], AMONG["blue"])])
#: **Every pairing**, the full task's pool (the revision's §5: "every pairing").
EVERY_PAIRING = POOL.number(list(POOL.choices))


# **The fixation point** (`parts/fixation.py`, `FIX`) and **the ring** (`parts/ring.py`, `ring`)
# are the library's shared parts (wl-xcon's paradigms design §5.12, step 1), each with its
# settings, which stand in `params` below where they stood.

#: **The number of discs, the pop-out's own** (the PI, 2026-12-06: "the staircase should not be
#: used for crowding the array"): the ring's `set_size`, in its place among the ring's settings,
#: but read here as Crowd's one count, since Alone's one disc and Fade-in's four are their
#: conditions' values and Crowd's condition gives none. **Its start, 8, is the builder's**: the PI
#: set one count, not its number; 8 lies inside the 4 to 12 Crowd's staircase stepped over. The
#: highest, 36, is the PI's, as the ring's own is. A person's live value overrides every stage's,
#: as any condition's value gives way to one (wl-xcon's engine spec §14.7).
SET_SIZE = Param("set_size", unit="objects", low=1, high=36, start=8,
                 why="a run builds every disc before its first frame, so a set size needs a "
                     "highest: 36, the PI's (2026-11-19)",
                 section="Stimuli/array",
                 label="Number of discs",
                 help="How many discs are on the ring in Crowd, the target included; Alone shows "
                      "one and Fade-in four.",
                 whole=True)
#: The ring's settings in the ring's order, with the pop-out's own number of discs in its place.
RING_SETTINGS = tuple(SET_SIZE if param.name == "set_size" else param for param in RING_PARAMS)

#: **The normal search's array**: the target, the odd one, among `set_size - 1` distractors.
ARRAY = ring()
#: **The special kinds' arrays** (the revision's §4 table). **The lone kinds' `n=1` is fixed**:
#: each kind is defined as one disc ("Either, as two kinds"), so no number a trainer sets, and its
#: one disc is the target's place, 0, with no place to choose.
ABSENT = ring(looks=P("distractor_color"), found_by="none")
EMPTY_PLACE = ring(looks=Blank(), found_by="none")
DISTRACTOR_ALONE = ring(n=1, looks=P("distractor_color"), found_by="none", placed=False)
ODD_ALONE = ring(n=1, placed=False)

#: The event codes this task strobes, from wl-xcon's `tasks/allocation.py`.
#: The answer's own (the reward's, no response's and the timeout's among them) are
#: `parts/next_saccade.py`'s.
FIX_ON, ABORT_NO_FIXATION, ABORT_FIXATION_BREAK, ARRAY_ON = 4096, 4100, 4101, 4103
OUTCOME_FIXATION_BREAK, OUTCOME_CORRECT_REJECT, OUTCOME_FALSE_ALARM = 4119, 4123, 4124
#: The revision's (its §7; wl-xcon's XC-543): the go, a catch's hold kept and broken, and each
#: special kind, strobed on its array's frame after `ARRAY_ON`.
GO_CUE, CATCH_FIXATION_HELD, CATCH_FIXATION_BREAK = 4139, 4140, 4141
SPECIAL_TARGET_ABSENT, SPECIAL_ODD_PLACE_EMPTY = 4142, 4143
SPECIAL_DISTRACTOR_ALONE, SPECIAL_ODD_ONE_ALONE = 4144, 4145


#: **Why the training plan's settings keep both ends** (the console settings plan's Task 11, as
#: `set_size` keeps its highest): wl-xcon's load checks read the whole range of each setting a
#: staircase or a bar reads (`bad-staircase`, `bad-plan`) and refuse one with an open side, and
#: the bars keep as many answers as a window's highest. The numbers were the builder's of
#: 2026-11-07, wide enough for a trainer; a side a standard reason covers takes that instead.
PLANNED = ("the training plan's load checks read its whole range, so it keeps both ends; "
           "the builder's")
#: Why each special kind's percentage is at most 100.
SHARE = "a share of trials is at most 100"
# Why each brightness is at most 80 cd/m², the colors' as the fixation point's, is `WHITE`, from
# `parts/fixation.py`. **The blank screen after an error** (`timeout_state`) and **each error's
# blank** (`BLANK`) are `parts/next_saccade.py`'s, every answer's here, the catch's included.

params = [
    # **Timing**, by their unit (the console settings design's §7): the PI's starting values
    # (§3.1, "that looks good"), each a value the trainer may change. A time below 0 cannot
    # be; none has a highest: a hold its state's own bound always ends first, below, is a
    # trial that cannot finish, refused where it is set (`impossible-trial`). `fix_hold` is
    # drawn non-aging each trial (`TASK.draws`); its start, 0.5 s, is what its timing switch's
    # fixed side holds.
    Param("inter_trial", unit="s", low=0.0, start=1.0,
          label="Time between trials",
          help="The blank screen before each trial begins, in seconds."),
    Param("fix_acquisition", unit="s", low=0.0, start=2.0,
          label="Time to find the fixation point",
          help="How long the animal has to look at the fixation point once it comes on."),
    Param("fix_hold", unit="s", low=0.0, start=0.5,
          label="Fixation hold",
          help="How long the animal holds its gaze on the fixation point before the discs "
               "appear."),
    # The go's delay after the discs (the revision's §3 item 5): 0, the reaction-time version,
    # the discs and the go on one frame (wl-xcon's TSK-78: a zero wait lasts no frame).
    Param("go_delay", unit="s", low=0.0, start=0.0,
          label="Delay before the go",
          help="How long the discs are up before the fixation point changes its look to say "
               "go, in seconds."),
    # **The answer's times**, the next saccade's (`parts/next_saccade.py`): the time to answer,
    # the hold on the target and the timeout after an error.
    *ANSWER_TIMES,
    # **The graces** (the PI, 2026-11-16, "Yes, a setting"), at the engine's own: a blink ends a
    # held fixation at once, and the tracker may stall 50 ms, the OpenIrisDPI paper's reported
    # stall maximum, a placeholder until a rig's tracker is measured (wl-xcon's S5, V3(a)).
    Param("blink_grace", unit="s", low=0.0, start=0.0,
          label="Blink allowance",
          help="How long a blink may hide the eye before the trial ends as a blink, in seconds."),
    Param("tracker_lost_grace", unit="s", low=0.0, start=0.05,
          label="Tracker dropout allowance",
          help="How long the eye tracker may lose the eye before the trial ends as tracker loss, "
               "in seconds."),
    # **The bounds on the engine's own waits** (the revision's §3; TSK-75: "bounds on the engine's
    # own waits"), settings since the revision, each at the number the task file fixed. Each is a
    # wait a hold or a landing cannot outlast: a hold its bound always ends first is a trial that
    # cannot finish, refused where it is set (`impossible-trial`), and one a drawn hold can
    # outlast is warned (`little-time-to-answer`).
    # The fixation hold's, the controller's (TSK-75): a hold the tracker's stalls keep from
    # completing ends there, as no fixation.
    Param("fix_hold_limit", unit="s", low=0.0, start=10.0, section="Timing/bounds",
          label="Fixation hold limit",
          help="How long the rig waits for a fixation hold to complete before ending the trial "
               "as no fixation."),
    # The landing's and the hold on the target's, the next saccade's (`parts/next_saccade.py`).
    *ANSWER_BOUNDS,
    # A catch's hold's, as the target's (the revision's plan).
    Param("catch_hold_limit", unit="s", low=0.0, start=3.0, section="Timing/bounds",
          label="Catch hold limit",
          help="How long the rig waits for a catch trial's hold to complete before ending the "
               "trial as no response."),
    # **Special trials** (the revision's §4; the PI, 2026-11-16, "A percentage per kind"): each
    # kind's percentage of trials, 0 to start, whole (the console interface design's goal 6);
    # past 100 together is warned where it is set (`specials-over-100`). And the catch's hold
    # after the go, 0.5 s (the revision's §6), a time a person may draw. Each kind's name keeps the
    # setting's ("odd place", "odd one"); its label says "target" since the drawings' try-out
    # revision.
    Param("target_absent_percent", unit="percent", low=0, high=100, start=0, why=SHARE,
          section="Special trials",
          label="Target absent trials",
          help="The percent of trials with every disc in the distractor color, a catch trial.",
          whole=True),
    Param("odd_place_empty_percent", unit="percent", low=0, high=100, start=0, why=SHARE,
          section="Special trials",
          label="Target place empty trials",
          help="The percent of trials with the distractors only, the target's place left empty, "
               "a catch trial.",
          whole=True),
    Param("distractor_alone_percent", unit="percent", low=0, high=100, start=0, why=SHARE,
          section="Special trials",
          label="Distractor alone trials",
          help="The percent of trials with one disc alone in the distractor color, a catch "
               "trial.",
          whole=True),
    Param("odd_one_alone_percent", unit="percent", low=0, high=100, start=0, why=SHARE,
          section="Special trials",
          label="Target alone trials",
          help="The percent of trials with the target alone, scored as a search.",
          whole=True),
    Param("catch_hold", unit="s", low=0.0, start=0.5, section="Special trials",
          label="Catch hold",
          help="How long the animal keeps looking at the fixation point after the go on a catch "
               "trial to earn its reward."),
    # **Gaze windows** (§3.1): the fixation window's radius in degrees, 2°; the discs'
    # windows a multiple of each disc's radius, 3.0 -- the 1.5° about a 1° disc they were.
    # A size's lowest stays open (one of 0 is refused where it is set); a multiple below 0
    # cannot be. Windows that overlap, or one smaller than its disc, are warned of at the
    # values set (`crowded-array`, `window-inside-object`), as the fixation window reaching
    # the discs' is (`answer-window-reaches-objects`).
    Param("fix_window", unit="deg", start=2.0, section="Gaze windows",
          label="Fixation window",
          help="How far from the fixation point the eye may be and still count as on it, in "
               "degrees."),
    Param("object_window", unit="× disc radius", low=0.0, start=3.0,
          section="Gaze windows",
          label="Disc window",
          help="How far from a disc's center the eye counts as on that disc, in multiples of "
               "the disc's radius."),
    # **The fixation point's two looks** (the revision's §2, the PI's rule), each a shape, a size,
    # a ring's hole, a hue, a saturation and a brightness (`parts/fixation.py`).
    *FIXATION_PARAMS,
    # **The array** (§3.1): the discs' size, its lowest open (a disc of 0° is refused where it
    # is set); and the ring's radius, how many discs (the pop-out's own, `SET_SIZE`), its layouts
    # and the target's place (`parts/ring.py`).
    Param("disc_size", unit="deg", start=1.0, section="Stimuli/array",
          label="Disc size",
          help="How wide each disc is, in degrees."),
    *RING_SETTINGS,
    # **The colors** (§3.2): the two looks each trial's pairing gives; their brightness at
    # full, cd/m² of macaque luminance ("15 cd/m² on every rig"), the color set file's own to
    # start, bounded as the fixation point's is (COL-29), its lowest open: at 0 or below a
    # color has no chromaticity, and a value a panel cannot show is refused where it is set
    # (`unrealizable-color`); and the target's and the distractors' luminance each a share of it
    # (the drawings' try-out revision; the PI, 2026-11-27, "Base plus two percents"): the
    # target's at full to start, as it was; the distractors' Fade-in's staircase from faint, full
    # in Crowd, its start the staircase's first level, so Fade-in starts faint.
    Param("odd_color", unit="appearance", choices=tuple(ODD.values()), section="Colors",
          label="Target color",
          help="The target's color, taken each trial from the pairings ticked."),
    Param("distractor_color", unit="appearance", choices=tuple(AMONG.values()),
          section="Colors",
          label="Distractor color",
          help="The color of the other discs, taken each trial from the pairings ticked."),
    Param("color_luminance", unit="cd/m2", high=80.0, start=ISOHUE.luminance_cd_m2, why=WHITE,
          section="Colors",
          label="Color brightness",
          help="How bright the colors are at full, in cd/m²; the target and the distractors each "
               "take a percent of it."),
    # "Target brightness", the distractors' twin (the PI's rule, 2026-11-27: "target/distractor
    # settings should always have the equivalent setting for the other"), 100% to start, so the
    # target is drawn at full as before; no staircase steps it.
    Param("target_fraction", unit="fraction", low=0.0, high=1.0, start=1.0,
          section="Colors",
          label="Target brightness",
          help="How bright the target is, as a percent of the color brightness.",
          percent=True),
    Param("distractor_fraction", unit="fraction", low=0.0, high=1.0, start=0.1,
          section="Colors",
          label="Distractor brightness",
          help="How bright the distractors are, as a percent of the color brightness.",
          percent=True),
    # **The pairings pooled** (§3.2): a pool holds one at least; a value past its twelve
    # pairings the pool refuses itself, so it declares no highest. With the colors it pairs
    # (the console interface rework's Task 9).
    Param("pairings", unit="pairings", low=1, start=FIRST_PAIRINGS, section="Colors",
          label="Color pairings",
          help="Pairs of a target color and a distractor color; each trial draws one of the pairs "
               "ticked.",
          whole=True),
    # **The bars** (§3.4), one pair for every stage: up at 75% right of the last 50 answers
    # at the stage's hardest step, back below 50% of the last 50 first answers ("80%
    # correct, last 50 trials", and on 2026-12-06, with the pop-out's base analyses, "change to
    # 75%"; "Below 50% of the last 50"), each read at every judgment.
    # **These and the staircase's settings keep both ends** (`PLANNED`): a bar is above 0, and
    # each window keeps as many answers as its highest.
    Param("move_up_bar", unit="fraction", low=0.5, high=1.0, start=0.75, why=PLANNED,
          section="Training/bars",
          label="Score to move up",
          help="The share of answers right at which the rig suggests moving up a stage.",
          percent=True),
    Param("move_up_window", unit="answers", low=1, high=200, start=50, why=PLANNED,
          section="Training/bars",
          label="Answers counted to move up",
          help="How many of the latest answers at the stage's hardest step the move-up score "
               "is taken over.",
          whole=True),
    Param("move_back_bar", unit="fraction", low=0.05, high=1.0, start=0.5, why=PLANNED,
          section="Training/bars",
          label="Score to move back",
          help="The share of answers right below which the rig suggests moving back a stage.",
          percent=True),
    Param("move_back_window", unit="answers", low=1, high=200, start=50, why=PLANNED,
          section="Training/bars",
          label="Answers counted to move back",
          help="How many of the latest answers the move-back score is taken over.",
          whole=True),
    # How far a suggestion's bar may be missed before it is withdrawn, in answers (the PI,
    # 2026-11-08: "Stay up until 3 below"): up at 40 of 50, it goes only below 37.
    Param("suggestion_margin", unit="answers", low=0, high=20, start=3, why=PLANNED,
          section="Training/suggestions",
          label="Suggestion margin",
          help="How many answers a score may fall short of its bar before the rig withdraws "
               "its suggestion.",
          whole=True),
    # **The staircase** (§3.4, "Automatic within a stage"): three right a level harder, one
    # wrong a level easier [@levitt1971transformed], in Fade-in only since the PI's rule of
    # 2026-12-06 ("the staircase should not be used for crowding the array"); and its step, the
    # distractors by a tenth of full, the builder's (§7); a step is above 0. A step set so fine
    # it makes no levels is warned of where it is set (`staircase-steps-unmade`).
    Param("staircase_down", unit="answers", low=1, high=10, start=3, why=PLANNED,
          section="Training/staircases",
          label="Right in a row to step harder",
          help="How many right answers in a row make the staircase one level harder.",
          whole=True),
    Param("staircase_up", unit="answers", low=1, high=10, start=1, why=PLANNED,
          section="Training/staircases",
          label="Wrong in a row to step easier",
          help="How many wrong answers in a row make the staircase one level easier.",
          whole=True),
    Param("fade_in_step", unit="fraction", low=0.05, high=1.0, start=0.1, why=PLANNED,
          section="Training/staircases",
          label="Fade-in brightness step",
          help="How much the distractors brighten or dim per Fade-in level, as a percent of "
               "full.",
          percent=True),
    # The staircase's easiest level, where Fade-in starts faintest: the distractors at a tenth
    # of full. Its hardest is the stage's own definition (full brightness), so it stays fixed
    # below.
    Param("fade_in_floor", unit="fraction", low=0.0, high=1.0, start=0.1,
          section="Training/staircases",
          label="Faintest distractors in Fade-in",
          help="How faint the distractors are at Fade-in's easiest level, as a percent of "
               "full.",
          percent=True),
]


def _structure(array: Stimulus, answer: list[State], *, kind: int | None = None,
               windows: list | None = None) -> Trial:
    """**One kind of trial, from the normal search's states** (the revision's §3 and §4): the
    fixation point on in its hold look, held, `array` on with it staying, then after `go_delay`
    the go, its act look -- and then `answer`, the states that score it: the search's saccade, or
    a catch's hold. A special kind's array edge marks its `kind` too, after `ARRAY_ON`."""
    shown = [Show(array), Mark(ARRAY_ON)] + ([] if kind is None else [Mark(kind)])
    return Trial(
        start="between",
        # Direct view, with the lab's other search tasks.
        view="direct",
        # Black ("On black, faint to full"): the default bottom layer, `None`.
        background=None,
        # Its counting table: the array appears on entering the delay, the go after it. A break
        # after it -- a look to empty space, leaving the odd one before its hold -- is spent, used
        # up as a wrong disc's trial is: the PI's rule makes these and an early saccade one kind of
        # error, each with the timeout (§3.1), and the lab's other pop-out search spends them too
        # (wl-xcon's `tasks/visual_search.py`). **An early saccade in the delay is owed**, not
        # spent: it ends the trial a fixation break, which wl-xcon owes wherever it falls (its
        # `task.REPEATED`), as the first pop-out design owes a break before the go; and so is a
        # break before the array. Each stage is one condition worked on past its first trial, so
        # neither brings a trial back: the next is drawn afresh.
        counting=Counting(after_stimulus=SPENT, appears="delay"),
        # The fixation point's window scores it throughout: before the go a hold, after it the
        # answer's saccade starting as the eye leaves it, or on a catch the hold kept.
        windows=windows or [Window("fix", at=(0.0, 0.0), radius=P("fix_window"), on="fix")],
        tolerances=Tolerances(blink=P("blink_grace"), tracker_lost=P("tracker_lost_grace")),
        params=params,
        states=[
            # The time between trials, a blank screen.
            State("between", go=[On(After(P("inter_trial")), "await_fix")]),
            State(
                "await_fix",
                enter=[Show(FIX), Mark(FIX_ON)],
                go=[
                    On(Entered("fix"), "hold_fix"),
                    On(
                        After(P("fix_acquisition")),
                        Outcome.NO_FIXATION,
                        do=[Mark(ABORT_NO_FIXATION)],
                    ),
                ],
            ),
            State(
                "hold_fix",
                go=[
                    # The discs on, the fixation point staying in its hold look.
                    On(Hold("fix", P("fix_hold")), "delay", do=shown),
                    # An early saccade: leaving the fixation point before the discs.
                    On(
                        Exited("fix"),
                        "early",
                        do=[Hide("fix"), Mark(ABORT_FIXATION_BREAK), Mark(TIMEOUT_ON)],
                    ),
                    # A bound on a hold the engine runs (`fix_hold_limit`).
                    On(After(P("fix_hold_limit")), Outcome.NO_FIXATION),
                ],
            ),
            State(
                "delay",
                go=[
                    # **Leaving first**: an eye that leaves on the frame the delay ends is an
                    # early saccade, since an exit is an edge the go state would never see
                    # (wl-xcon's EYE-30); listed after the wait, it would wait out the deadline.
                    On(Exited("fix"), "early",
                       do=[*BLANK, Mark(ABORT_FIXATION_BREAK), Mark(TIMEOUT_ON)]),
                    # **The go**: the fixation point takes its act look. At 0 this passes on
                    # the frame the delay is entered, the discs' (wl-xcon's TSK-78).
                    On(After(P("go_delay")), "go",
                       do=[Update("fix", looks=P("fix_act_look")), Mark(GO_CUE)]),
                ],
            ),
            *answer,
            timeout_state("early", Outcome.FIXATION_BREAK, OUTCOME_FIXATION_BREAK),
        ],
    )


# **The search's answer** (§3.1), the next saccade from fixation, scored where it lands, is
# `parts/next_saccade.py`'s `SEARCHED`.

#: **A catch's answer** (the revision's §4): keep looking at the fixation point for `catch_hold`
#: after the go, paid with the task's own reward, its amount the animal's and bounded as every
#: reward is; looking away is a false alarm, an error with the timeout ("An error, counted"); a
#: hold its bound ends first is no response.
CAUGHT = [
    State(
        "go",
        go=[
            On(
                Hold("fix", P("catch_hold")),
                Outcome.CORRECT_REJECT,
                do=[Mark(CATCH_FIXATION_HELD), Mark(OUTCOME_CORRECT_REJECT),
                    Mark(REWARD_COMMANDED), Reward("reward_correct")],
            ),
            On(Exited("fix"), "false_alarm",
               do=[*BLANK, Mark(CATCH_FIXATION_BREAK), Mark(TIMEOUT_ON)]),
            On(After(P("catch_hold_limit")), Outcome.NO_RESPONSE,
               do=[Mark(OUTCOME_NO_RESPONSE)]),
        ],
    ),
    timeout_state("false_alarm", Outcome.FALSE_ALARM, OUTCOME_FALSE_ALARM),
]
#: The search's windows: the fixation point's, and each disc's a multiple of its own radius,
#: `object_window` (the console settings design's §5; the PI, 2026-11-16, "Grows in proportion"),
#: so it follows its disc.
SEARCH_WINDOWS = [
    Window("fix", at=(0.0, 0.0), radius=P("fix_window"), on="fix"),
    ObjectWindows(of="search", scale=P("object_window")),
]

search = _structure(ARRAY, SEARCHED, windows=SEARCH_WINDOWS)
target_absent = _structure(ABSENT, CAUGHT, kind=SPECIAL_TARGET_ABSENT)
odd_place_empty = _structure(EMPTY_PLACE, CAUGHT, kind=SPECIAL_ODD_PLACE_EMPTY)
distractor_alone = _structure(DISTRACTOR_ALONE, CAUGHT, kind=SPECIAL_DISTRACTOR_ALONE)
odd_one_alone = _structure(ODD_ALONE, SEARCHED, kind=SPECIAL_ODD_ONE_ALONE,
                           windows=SEARCH_WINDOWS)

#: **The stages** (§3.3, "Alone, Fade-in, Crowd"), easiest first. Each is one condition, worked
#: until the trainer moves on; its own value -- one disc, four, the distractors at full -- a
#: condition's, which a person's live value overrides. **Crowd's condition gives no number of
#: discs**: Crowd shows the run's `set_size`, one count, a console setting (the PI, 2026-12-06:
#: "the staircase should not be used for crowding the array"), so Crowd has no staircase and
#: every one of its answers is at its hardest step. Each stage's bar is `move_up_bar` right of its
#: last `move_up_window` answers at its hardest step ("80% correct, last 50 trials", changed on
#: 2026-12-06 to 75%: "change to 75%"; "Hardest step reached, 80% there"). Fade-in's staircase's
#: floor is a setting, faint to start (`fade_in_floor`), and so are its step and counts; **its
#: hardest end stays fixed, 1.0**, since it is the stage's own definition of its hardest step --
#: the distractors at full, so the odd one differs by color alone -- which the bar to move up is
#: judged at. It declares no start, so it starts, the first time the run enters Fade-in, at the
#: level nearest the run's value of its setting, which the trainer picks at the run's start; **a
#: stage the run returns to resumes at the level its staircase was at when the run left it** (the
#: PI, 2026-11-08: "Pick up where it left"). It names its hardest step in the trainer's words,
#: which the prompt to move up says (the PI's sketch, §3.5). **Each condition's `target=1` is
#: fixed**: a stage is one condition worked on until a person moves the run, its targets a minimum
#: met at its first trial, so the number changes nothing a trainer could want.
UP = (P("move_up_bar"), P("move_up_window"))
STEPPED = {"down": P("staircase_down"), "up": P("staircase_up")}
TRAINING = Plan(
    [
        Block("Alone", [Condition("alone", {"set_size": 1}, target=1)], criterion=UP),
        Block(
            "Fade-in",
            [Condition("fade_in", {"set_size": 4}, target=1)],
            criterion=UP,
            staircase=Staircase(
                "distractor_fraction", Steps(P("fade_in_floor"), 1.0, P("fade_in_step")),
                **STEPPED,
                hardest="the distractors are at full brightness",
            ),
        ),
        Block("Crowd", [Condition("crowd", {"distractor_fraction": 1.0}, target=1)],
              criterion=UP),
    ],
    # "Rig suggests, trainer confirms"; back below `move_back_bar` of the last `move_back_window`
    # ("Below 50% of the last 50"); each suggestion standing until its bar is missed by more than
    # `suggestion_margin` answers ("Stay up until 3 below", the PI, 2026-11-08).
    order=ByCriterion(fall_back=(P("move_back_bar"), P("move_back_window")), confirm=True,
                      margin=P("suggestion_margin")),
    # **The full task** (the revision's §5, the controller's reading, which the PI checks): Crowd
    # with all 12 discs and its condition's distractors at full, from every pairing. Since Crowd
    # lost its staircase (the PI, 2026-12-06), whose last level gave the 12 discs, the full task
    # gives them itself, as the revision's §5 says ("all 12 discs").
    full=FullTask("Crowd", {"pairings": EVERY_PAIRING, "set_size": 12}),
)

TASK = Task(
    name="popout_search",
    title="Pop-out search",
    designed_by=("Jake Westerberg",),
    design_documents=(
        "wl-xcon:docs/superpowers/specs/2026-11-07-popout-search-design.md",
        "wl-xcon:docs/superpowers/specs/2026-11-16-popout-revision-design.md",
    ),
    code=100,
    home="search_and_attention",
    structures={
        "search": search,
        "target_absent": target_absent,
        "odd_place_empty": odd_place_empty,
        "distractor_alone": distractor_alone,
        "odd_one_alone": odd_one_alone,
    },
    default="search",
    reaction_time=ReactionTime(
        state="go",
        to=("flight",),
        note=(
            "from the go, the frame the fixation point takes its act look, to the eye leaving "
            "the fixation window"
        ),
    ),
    choice=Choice(objects=("search.target", "search.distractor"), by="saccade"),
    meanings={
        "inter_trial": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "the blank screen between trials: time, not a judgment")),
        "timeout": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "the blank screen after an error, a consequence: it costs the animal time, and makes "
            "no trial easier or harder")),
        "go_delay": Meaning(CLEAR_CUT, CRITERION, raising=HARDER, note=(
            "a longer delay is a longer hold on the fixation point with the discs up, which the "
            "animal must keep before it may answer")),
        "catch_hold": Meaning(CLEAR_CUT, CRITERION, raising=HARDER, note=(
            "a longer hold on a catch is longer to keep looking at the fixation point after the "
            "go")),
        "fix_hold_limit": Meaning(CLEAR_CUT, CRITERION, raising=EASIER, note=(
            "a later bound leaves more time for a fixation hold the tracker's stalls hold up")),
        "landing_limit": Meaning(CLEAR_CUT, CRITERION, raising=EASIER, note=(
            "a later bound leaves more time for the answer's saccade to land")),
        "target_hold_limit": Meaning(CLEAR_CUT, CRITERION, raising=EASIER, note=(
            "a later bound leaves more time for the hold on the target to complete")),
        "catch_hold_limit": Meaning(CLEAR_CUT, CRITERION, raising=EASIER, note=(
            "a later bound leaves more time for a catch's hold to complete")),
        "blink_grace": Meaning(CLEAR_CUT, CRITERION, raising=EASIER, note=(
            "a longer grace lets a longer blink pass without ending a held fixation")),
        "tracker_lost_grace": Meaning(CLEAR_CUT, CRITERION, raising=EASIER, note=(
            "a longer grace lets a longer tracker dropout pass without ending the trial")),
        **{name: Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how often this kind of special trial is drawn, not what a trial asks"))
           for name in ("target_absent_percent", "odd_place_empty_percent",
                        "distractor_alone_percent", "odd_one_alone_percent")},
        **{name: Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "the fixation point's shape, which tells the animal to hold or to act; no shape is "
            "easier in general"))
           for name in ("fix_look", "fix_act_look")},
        **{name: Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "the ring's hole, where the fixation point is a ring"))
           for name in ("fix_hole", "fix_act_hole")},
        **{name: Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "the fixation point's hue, which at no saturation shows none"))
           for name in ("fix_color", "fix_act_color")},
        **{name: Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "how much hue the fixation point shows, its brightness held"))
           for name in ("fix_saturation", "fix_act_saturation")},
        "set_size": Meaning(EXPECTED, STIMULUS, raising=HARDER, note=(
            "more discs are more to look past while the animal learns the target; once it finds "
            "the target by color, a denser ring can make it stand out more, as in a trained "
            "pop-out search"), overrides=(
            "a training stage: Alone shows one disc and Fade-in four, Crowd the number set (the "
            "PI, 2026-11-07 and 2026-12-06)")),
        "distractor_fraction": Meaning(EXPECTED, STIMULUS, raising=HARDER, note=(
            "dimmer distractors let the target stand out by brightness; at the target's "
            "brightness they match its luminance and it differs by color alone. An animal "
            "already using color may find bright distractors no harder")),
        # The builder's reading (the drawings' try-out revision's Ruling 5; wl-xcon's TSK-81), as
        # the color brightness's: a live raise keeps trials out of moving up (TRN-14).
        "target_fraction": Meaning(EXPECTED, STIMULUS, raising=EASIER, relative_to=BACKGROUND,
                                   note=(
            "a brighter target on black is easier to see, as the color brightness is; the "
            "distractors' share is its own setting")),
        # Where the target is (the revision): no place is easier, and held at one place the
        # animal could answer by place rather than by color, so **a trial at a chosen position
        # counts toward neither moving up nor moving back** (the PI, 2026-11-28, on the revision's
        # review: "Don't count them"; wl-xcon's `task.chosen_places`, TRN-15), which no meaning
        # says: it is the engine's rule for every place setting.
        "target_place": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "where on the ring the target is drawn; held at one place, the animal could answer "
            "by place rather than by color, so trials at a chosen position count toward no move")),
        "target_position": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "which ring position holds the target when one is chosen; no position is easier in "
            "general")),
        "odd_color": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "which of the four colors the target takes, drawn from the pool each trial; the four "
            "are equal in macaque luminance, so none is easier by brightness")),
        "distractor_color": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "which of the four colors the distractors take, drawn from the pool each trial")),
        "pairings": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "which pairings of target color and distractor color are drawn; widening the pool "
            "adds pairings, not difficulty")),
        "disc_size": Meaning(EXPECTED, STIMULUS, raising=EASIER, note=(
            "larger discs are easier to see and to land a saccade on; the windows are their own "
            "settings")),
        "ring_radius": Meaning(NOT_DIFFICULTY, STIMULUS, note=(
            "how far the ring sits from fixation, as the shared list's array_eccentricity: what "
            "moving it does depends on the search")),
        "fix_size": Meaning(EXPECTED, STIMULUS, raising=EASIER, note=(
            "a larger fixation point is easier to find")),
        "fix_act_size": Meaning(EXPECTED, STIMULUS, raising=EASIER, note=(
            "a larger fixation point is easier to find, as its hold look's size")),
        "fix_act_luminance": Meaning(EXPECTED, STIMULUS, raising=EASIER, relative_to=BACKGROUND,
                                     note=(
            "a point farther in luminance from the background is easier to find, as its hold "
            "look's brightness")),
        "color_luminance": Meaning(EXPECTED, STIMULUS, raising=EASIER, relative_to=BACKGROUND,
                                   note=(
            "brighter discs on black are easier to see, as a target's luminance is; every color "
            "and the target's and the distractors' shares move together, so the target still "
            "differs by color alone where the two shares are equal")),
        "move_up_bar": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "when the rig suggests moving up or widening the pool, not what a trial asks")),
        "move_up_window": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how many answers the bar to move up reads, not what a trial asks")),
        "move_back_bar": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "when the rig suggests moving back, not what a trial asks")),
        "suggestion_margin": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how long a suggestion stands once made, not what a trial asks")),
        "move_back_window": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how many first answers the bar to move back reads, not what a trial asks")),
        "staircase_down": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how many right in a row step the staircase harder, between trials; its level is "
            "the difficulty, not this")),
        "staircase_up": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how many wrong in a row step the staircase easier, between trials")),
        "fade_in_step": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "how far apart Fade-in's levels are; the level the staircase gives is the difficulty")),
        "fade_in_floor": Meaning(NOT_DIFFICULTY, NEITHER, note=(
            "where Fade-in's staircase starts at its faintest; the level the staircase gives is the "
            "difficulty")),
    },
    # The rig fixes the head, as the lab's other rig tasks need it.
    needs_fixed_head=True,
    pool=POOL,
    plans={"training": TRAINING},
    draws={
        # **"Array layouts", the ring's turn, anywhere, each trial** (the PI, 2026-11-28, on the
        # drawings' try-out revision's review: "Whole circle to start", taking back the fixed turn
        # 0° of his answer 1 the same day): in every stage, so the Alone stage's one disc, and the
        # lone kinds', is anywhere on the circle, and the target is anywhere on a ring's discs; a
        # narrower draw would teach a place. A person sets a list, 0 and 45 say, on its card when
        # he wants one. A trial a drum brings back keeps its layout, as it keeps its pairing.
        "array_rotation": Uniform(0.0, 360.0, repeat=SAME),
        # The fixation hold, non-aging from 0.75 to 1.25 s, the PI's published foreperiod "to
        # reduce expectancy" [@westerberg2020priming] (the revision's §6), drawn afresh on a trial
        # brought back, so a repeat teaches no wait.
        "fix_hold": NonAging.between(0.75, 1.25, repeat=FRESH),
    },
    # **The rules, each one box with one Apply** (wl-xcon's console interface design, goal 8; the
    # PI, 2026-11-19, "One box after Timing"), read as the trainer says them: each setting's field
    # stands in its place, the bars as percents.
    groups=(
        Group("Special trials", ("target_absent_percent", "odd_place_empty_percent",
                                 "distractor_alone_percent", "odd_one_alone_percent",
                                 "catch_hold"),
              "Of every 100 trials: {target_absent_percent} target absent, "
              "{odd_place_empty_percent} target place empty, {distractor_alone_percent} a "
              "distractor alone, {odd_one_alone_percent} the target alone; a catch is held "
              "{catch_hold}"),
        # **"Target position", one idea, one box** (the drawings' try-out revision; the
        # controller's ruling): its place and its position, one summary line and one Apply.
        # The sentence reads "The target at any position", or "The target at chosen position
        # [2]": the console shows the position's field only when chosen, as the line says the
        # position only then (wl-xcon's Task 8 of that revision, the PI's "i hate unpolished
        # elements": the longer sentence wrapped a fragment onto a line of its own).
        Group("Target position", ("target_place", "target_position"),
              "The target at {target_place} position {target_position}"),
        Group("Move up", ("move_up_bar", "move_up_window"),
              "Move up when at least {move_up_bar} of the last {move_up_window} answers at the "
              "hardest step are right"),
        Group("Move back", ("move_back_bar", "move_back_window"),
              "Move back when fewer than {move_back_bar} of the last {move_back_window} answers "
              "are right"),
        Group("Staircase", ("staircase_down", "staircase_up"),
              "One level harder after {staircase_down} right in a row, one level easier after "
              "{staircase_up} wrong in a row"),
    ),
    # **The special trials** (the revision's §4), each kind's share cumulated in this order as
    # each trial is drawn; three catches and the probe.
    specials=(
        Special("target_absent", P("target_absent_percent"), "target_absent"),
        Special("odd_place_empty", P("odd_place_empty_percent"), "odd_place_empty"),
        Special("distractor_alone", P("distractor_alone_percent"), "distractor_alone"),
        Special("odd_one_alone", P("odd_one_alone_percent"), "odd_one_alone"),
    ),
)
