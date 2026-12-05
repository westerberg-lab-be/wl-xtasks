"""The next saccade's answer: the next saccade from fixation answers, scored where it lands.

**The answer rule** (the PI, 2026-11-07: "anything other than looking at the target with the next
saccade from fix to the target is an error"): from the go, the answer begins as the eye leaves the
fixation window; landing on the target and holding it `target_hold` is correct and pays one
reward; landing on another disc, landing on empty space, a second saccade before landing, or
leaving the target before its hold are errors, each with the blank screen of the timeout, no reward,
the trial keeping its own outcome. No saccade within `response_deadline` of the go is no response.

**A shared part** (wl-xcon's paradigms design §5.12, step 1): `SEARCHED` is the pop-out's, moved
here unchanged from wl-xtasks' `tasks/popout_search.py` as `drawings-revision` (bd15a5b) left it,
where its § numbers are the pop-out's first design's (wl-xcon's
`docs/superpowers/specs/2026-11-07-popout-search-design.md`), with **the error's blank and timeout**
every answer of such a task shares (`BLANK`, `timeout_state`), a catch's included, and the event
codes they strobe. A task puts `SEARCHED`'s states after its go state, named `"go"`, and splices
`ANSWER_TIMES` and `ANSWER_BOUNDS` into its `params` where its answer's settings stand. It reads a
fixation point shown and windowed as `"fix"` and an array shown as `"search"` with its target and
distractors (`"search.target"`, `"search.distractor"`), and a reward named `"reward_correct"`.
"""

from wl_xcon.task import (
    After,
    Exited,
    Hide,
    Hold,
    Mark,
    On,
    Outcome,
    P,
    Param,
    Reward,
    SaccadeOnset,
    SaccadeTo,
    State,
)

#: The event codes this part strobes, from wl-xcon's `tasks/allocation.py`.
SACCADE_ONSET, TARGET_ACQUIRED, REWARD_COMMANDED, DISTRACTOR_ACQUIRED = 4098, 4099, 4102, 4104
OUTCOME_CORRECT, OUTCOME_WRONG_TARGET, OUTCOME_NO_RESPONSE = 4110, 4113, 4117
OUTCOME_ABORT, OUTCOME_TARGET_BREAK = 4118, 4120
TIMEOUT_ON = 4138


def timeout_state(state: str, outcome: Outcome, reason: int) -> State:
    """**The blank screen after an error** (§3.1, "A short timeout"): nothing shown for `timeout`
    seconds, no reward, then the trial ends with the error's own `outcome`, its reason strobed
    just before the trial's end marker, which several outcomes share."""
    return State(state, go=[On(After(P("timeout")), outcome, do=[Mark(reason)])])


#: Each error's blank begins: the fixation point and the array off, on one frame.
BLANK = [Hide("fix"), Hide("search")]

#: **The answer's times**, in the order a task's `params` holds them, after its go's delay: the
#: PI's starting values (§3.1, "that looks good"), each a value the trainer may change. A time
#: below 0 cannot be; none has a highest.
ANSWER_TIMES = (
    Param("response_deadline", unit="s", low=0.0, start=1.0,
          label="Time to answer",
          help="How long the animal has, once the fixation point says go, to start its look "
               "away from the center."),
    # Said for the target, as every label is since the drawings' try-out revision (the PI,
    # 2026-11-27: "too task specific ... e.g. hold target"); no distractor twin, since a look
    # landing on a distractor is an error at once (his answer 3 of 2026-11-28).
    Param("target_hold", unit="s", low=0.0, start=0.3,
          label="Target hold",
          help="How long the animal keeps looking at the target to earn its reward."),
    Param("timeout", unit="s", low=0.0, start=2.0,
          label="Timeout after an error",
          help="How long the screen stays blank after an error, with no reward."),
)
#: **The bounds on the answer's waits** (the pop-out revision's §3; wl-xcon's TSK-75: "bounds on
#: the engine's own waits"), in the order a task's `params` holds them, after its fixation hold's
#: bound: each a wait a landing or a hold cannot outlast, at the number the task file fixed.
ANSWER_BOUNDS = (
    # The landing's, the builder's (TSK-74 (d), "an engineering bound"), far longer than any
    # saccade lasts: an eye that stays put after leaving the fixation window ends there, astray.
    Param("landing_limit", unit="s", low=0.0, start=0.3, section="Timing/bounds",
          label="Saccade landing limit",
          help="How long the rig waits for the look away from the center to land before scoring "
               "it as empty space."),
    # The hold on the target's, the controller's (TSK-75), as the fixation hold's.
    Param("target_hold_limit", unit="s", low=0.0, start=3.0, section="Timing/bounds",
          label="Target hold limit",
          help="How long the rig waits for a hold on the target to complete before ending the "
               "trial as no response."),
)

#: **The search's answer** (§3.1): the next saccade from fixation, scored where it lands.
SEARCHED = [
    State(
        "go",
        go=[
            # The answer begins: the eye leaves the fixation window, and `flight` scores the
            # saccade where it lands.
            On(Exited("fix"), "flight", do=[Mark(SACCADE_ONSET)]),
            On(
                After(P("response_deadline")),
                Outcome.NO_RESPONSE,
                do=[Mark(OUTCOME_NO_RESPONSE)],
            ),
        ],
    ),
    State(
        "flight",
        go=[
            On(SaccadeTo("search.target"), "on_target", do=[Mark(TARGET_ACQUIRED)]),
            On(
                SaccadeTo("search.distractor"),
                "wrong",
                do=[*BLANK, Mark(DISTRACTOR_ACQUIRED), Mark(TIMEOUT_ON)],
            ),
            # Empty space: the saccade landed on no disc. The saccade in flight as this state
            # began counts here only where it lands; one that begins here is a second look,
            # an error, wherever it goes. An eye that stays put ends on its bound,
            # `landing_limit`.
            On(SaccadeOnset(), "astray", do=[*BLANK, Mark(TIMEOUT_ON)]),
            On(After(P("landing_limit")), "astray", do=[*BLANK, Mark(TIMEOUT_ON)]),
        ],
    ),
    State(
        "on_target",
        go=[
            On(
                Hold("search.target", P("target_hold")),
                Outcome.CORRECT,
                do=[Mark(OUTCOME_CORRECT), Mark(REWARD_COMMANDED), Reward("reward_correct")],
            ),
            On(Exited("search.target"), "broke", do=[*BLANK, Mark(TIMEOUT_ON)]),
            # A hold runs its own time, bounded (`target_hold_limit`).
            On(After(P("target_hold_limit")), Outcome.NO_RESPONSE,
               do=[Mark(OUTCOME_NO_RESPONSE)]),
        ],
    ),
    timeout_state("wrong", Outcome.WRONG_TARGET, OUTCOME_WRONG_TARGET),
    timeout_state("astray", Outcome.ABORT, OUTCOME_ABORT),
    timeout_state("broke", Outcome.TARGET_BREAK, OUTCOME_TARGET_BREAK),
]
