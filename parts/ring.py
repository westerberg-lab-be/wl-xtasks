"""The ring: discs on a true circle about the fixation point, its layouts, and the target's place.

**A shared part** (wl-xcon's paradigms design §5.12, step 1): `ring` is the pop-out's `_ring`, moved
here unchanged from wl-xtasks' `tasks/popout_search.py` as `drawings-revision` (bd15a5b) left it --
with its layouts (`array_rotation`, "Array layouts") and the target's place ("Target position",
`target_place` and `target_position`) from the PI's try-out of the setting drawings (2026-11-27,
wl-xcon's `docs/superpowers/specs/2026-11-27-drawings-tryout-revision-design.md`, his answers of
2026-11-28; wl-xcon's TSK-81, TSK-82, TSK-83) -- with the settings it reads. § numbers are the
pop-out's first design's (wl-xcon's `docs/superpowers/specs/2026-11-07-popout-search-design.md`).

A task builds each of its arrays with `ring` and splices `RING_PARAMS` into its `params` where its
ring's settings stand. **What the ring does not declare is the task's**: the discs' own looks and
their size (`looks` and `among`, which start at the task's `odd_color` and `distractor_color`), the
draw of the layouts each trial (the task's `draws`), the box that shows "Target position" (the
task's `groups`) and every window. Every array is a stimulus named `search`.
"""

from wl_xcon.task import ANY_PLACE, CHOSEN_PLACE, Array, P, Param, Stimulus


def ring(*, n: object = P("set_size"), looks: object = P("odd_color"),
         among: object = P("distractor_color"), found_by: str = "look",
         placed: bool = True) -> Stimulus:
    """**The ring** (§3.1): discs `disc_size` across (1° to start) on a true circle `ring_radius`
    from fixation (8° to start), its first disc at the layout's turn, `array_rotation` (drawn over
    the whole circle each trial to start, the task's `draws`; a list or a range a person sets on
    its card), so a ring of one disc, the Alone stage's and the lone kinds', sits anywhere on the
    circle; and **the target placed on it by "Target position"** (the drawings' try-out
    revision): at "any" (`target_place`, to start) each trial among the ring's own discs with
    equal chance, so the target is any of the layout's discs; at
    "chosen" at `target_position`, counted from 0 at the first disc, counterclockwise, one past the
    ring falling back to "any" (wl-xcon's `Array.place`). **The lone kinds' one disc is place 0,
    unplaced** (`placed` false): a ring of one has no other place, and placed it would warn a
    chosen position past its ring (`target-place-past-ring`) for every position but 0, whatever
    the kinds' shares. Every kind of trial's array is a stimulus named
    `search`, so the windows, the choice and the record read one name. **At the starts**, twelve
    discs on the 8° ring are 4.13° apart, so their 1.5° windows never overlap. **At other values
    they can**: on the 8° ring windows wider than 2.06° would, and on a 4° ring twelve discs are
    2.07° apart, which the 1.5° windows already overlap at (computed 2026-11-07). No range holds
    them apart: wl-xcon judges the layout at the values set, at load and as each changes, and
    warns where windows overlap (`crowded-array`), where discs touch (`objects-touch`) and where a
    disc's window is smaller than the disc (`window-inside-object`); the trainer keeps them apart.
    **The fixation window, whose exit starts the answer, must stay clear of the discs' windows
    too**: on a ring smaller than the two radii together a look to the odd one could land inside
    it, never leave it, and end as no response with no reward; wl-xcon warns of it as the values
    set make it so (`answer-window-reaches-objects`)."""
    return Stimulus(
        "search",
        # The array's center is the fixation point's, fixed with it.
        at=(0.0, 0.0),
        looks=Array(
            n=n,
            radius=P("ring_radius"),
            # The target's place, read by every ring of `set_size` discs, so a catch's empty or
            # absent target sits where the search's target would (the drawings' try-out revision).
            target=P("target_position") if placed else 0,
            looks=looks,
            among=among,
            phase=P("array_rotation"),
            found_by=found_by,
            place=P("target_place") if placed else None,
        ),
    )


#: **The ring's settings**, in the order a task's `params` holds them, after its discs' size.
RING_PARAMS = (
    # **The ring** (§3.1): its radius, a distance, which below 0 cannot be; how many discs, up
    # to 36 by hand, a highest kept since a run builds every disc before its first frame
    # (wl-xcon's `unbounded-set-size` refuses a set size without one), a task that reads its own
    # count putting its own `set_size` in this one's place (the pop-out's Crowd, the PI,
    # 2026-12-06); and the ring's layouts, its turn, written from 0 to 360.
    Param("ring_radius", unit="deg", low=0.0, start=8.0, section="Stimuli/array",
          label="Ring distance from center",
          help="How far the ring of discs sits from the fixation point, in degrees."),
    Param("set_size", unit="objects", low=1, high=36, start=4,
          why="a run builds every disc before its first frame, so a set size needs a "
              "highest: 36, the PI's (2026-11-19)",
          section="Stimuli/array",
          label="Number of discs",
          help="How many discs are on the ring, the target included.",
          whole=True),
    # **"Array layouts"** (the drawings' try-out revision; the PI, 2026-11-27: "I don't understand
    # odd disc direction"): where the ring's first disc sits, its name kept, which the record and
    # wl-preproc read. **Drawn over the whole circle to start** (the task's `draws`; the PI,
    # 2026-11-28, on the revision's review: "Whole circle to start"), as before the revision; a
    # person sets a list of turns, 0 and 45 say, or a range on its card (wl-xcon's TSK-83), each
    # trial taking one, a repeat keeping its own. Its start, 0, is what a run without the draw
    # would show.
    Param("array_rotation", unit="deg", low=0.0, high=360.0, start=0.0,
          why="a direction, written from 0 to 360 (the PI, 2026-10-30)",
          section="Stimuli/array",
          label="Array layouts",
          help="Where the ring's first disc sits, in degrees; drawn as a list, each trial takes "
               "one of its layouts."),
    # **"Target position"** (the revision; his "Two clear settings"), two settings in one box
    # (the task's group "Target position"), since a box shows at most 30 segments and every
    # position up to the largest ring is allowed (his answer 4): the place, "any" to start --
    # each trial the target among the ring's own discs with equal chance, so the animal learns
    # its color, not a place -- or "chosen"; and the position chosen, a whole number counted from
    # 0 at the first disc, counterclockwise, as the record numbers the discs. One past the trial's
    # ring falls back to "any" for that trial, with a warning (his answer 2; wl-xcon's TSK-82).
    Param("target_place", unit="place", choices=(ANY_PLACE, CHOSEN_PLACE), start=ANY_PLACE,
          section="Stimuli/array",
          label="Target position",
          help="Where on the ring the target is: any, an equal chance each trial, or the chosen "
               "position."),
    Param("target_position", unit="position", low=0, high=35, start=0,
          why="the largest ring is 36 discs, the set size's highest, so positions 0 to 35",
          section="Stimuli/array",
          label="Chosen position",
          help="The ring position that holds the target when chosen, from zero at the first "
               "disc, counterclockwise; past the ring, any.",
          whole=True),
)
