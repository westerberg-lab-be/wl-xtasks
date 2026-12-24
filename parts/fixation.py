"""The fixation point: its two looks, their hues, and the point itself, at the center.

**The lab's fixation rule, for every task** (the PI, 2026-11-16; wl-xcon's TSK-79): "we should
have a fix color that indicates that the monkey should be looking at fixation, eg, a gray fix dot.
then when the monkey should "act" (or in the case of a catch, maintain fix), the fix dot changes in
some way". The point has two looks, each a setting -- its *hold* look ("keep looking here") and its *act*
look ("act now", or on a catch "keep holding") -- each a shape (a disc, a ring, a square), a size, a
ring's hole, a hue, a saturation and a brightness, and **it is never hidden as a go cue**: the go is
an `Update` of the point to its act look, and the reaction time runs from it. Each look's color is
one of the four colors of `stimuli/isohue.json` at its own saturation, which starts at 0, the set's
gray at the point's brightness.

**A shared part** (wl-xcon's paradigms design §5.12, step 1): moved here unchanged from wl-xtasks'
`tasks/popout_search.py` as `drawings-revision` (bd15a5b) left it, where its § numbers are the
pop-out's designs' (wl-xcon's `docs/superpowers/specs/2026-11-07-popout-search-design.md` and
`2026-11-16-popout-revision-design.md`, "the revision"). A task imports `FIX` to show and
`FIXATION_PARAMS` to splice into its `params` where its fixation point's settings stand; the point's
window, and the go's `Update` to `fix_act_look`, are the task's. A task using it shows the point as
`"fix"`.
"""

from pathlib import Path

from wl_xcon.photometry import ColorSet, ColorSetLight
from wl_xcon.task import Annulus, Disc, P, Param, Square, Stimulus

#: **The four colors**, the library's own, read by a path relative to this file, as a task reads
#: its stimuli: each look's hue is one of them.
ISOHUE = ColorSet.load(Path(__file__).resolve().parents[1] / "stimuli" / "isohue.json")
#: Their names, in the file's order: blue, purple, red, green.
COLORS = tuple(ISOHUE.colors)

#: **Why a brightness is at most 80 cd/m²**: the fixation point's here, and the colors' of a task
#: that bounds them alike.
WHITE = "white on the default calibration, the published sRGB 80 cd/m² (COL-29)"


def _looks(size: str, hole: str, color: str) -> tuple:
    """**One look's three shapes** (the fixation rule: "changes color or shape or hollows out"): a
    disc `size` across, a ring as wide with a hole `hole` across, and a square `size` on a side,
    each lit by the look's own color, `color`."""
    return (
        Disc(size=P(size), color=P(color)),
        Annulus(inner=P(hole), outer=P(size), color=P(color)),
        Square(size=P(size), color=P(color)),
    )


def _hues(saturation: str, luminance: str) -> tuple:
    """**One look's hues**: each of the four colors as a light at the look's own `saturation`
    (0, the set's gray, to 1, the color as the set shows it, its macaque luminance held) and
    brightness `luminance`, cd/m²."""
    return tuple(ColorSetLight(ISOHUE, color, saturation=P(saturation), luminance=P(luminance))
                 for color in COLORS)


#: **The fixation point's two looks** (the revision's §2): its *hold* look until the go, a disc to
#: start, and its *act* look from the go, a ring to start ("Hollows out"), each built from its own
#: size, hole, hue, saturation and brightness.
HOLD_LOOKS = _looks("fix_size", "fix_hole", "fix_color")
ACT_LOOKS = _looks("fix_act_size", "fix_act_hole", "fix_act_color")
HOLD_HUES = _hues("fix_saturation", "fix_luminance")
ACT_HUES = _hues("fix_act_saturation", "fix_act_luminance")

# The fixation point, at the center: a fixed place, since the ring and every window are about it.
# It is drawn in its hold look; the go changes it to its act look, never hiding it.
FIX = Stimulus("fix", at=(0.0, 0.0), looks=P("fix_look"))

#: **The fixation point's settings**, in the order a task's `params` holds them.
FIXATION_PARAMS = (
    # **The fixation point's two looks** (the revision's §2, the PI's rule): each a shape, a
    # size (0.3° to start, as it was), a ring's hole (0.15°, half its width, the builder's), a
    # hue, a saturation and a brightness (40 cd/m², as it was), the act look the hold look
    # hollowed out to start. A size's lowest stays open, as the discs' does; a hole below 0
    # cannot be. Each brightness is bounded at the default calibration's white until a panel is
    # measured (wl-xcon's COL-29). Each saturation starts at 0, the set's gray at the point's
    # brightness -- D65, the lab's gray, as the point was (the PI, 2026-10-07) -- and each hue
    # at the set's first, which at 0 shows no hue.
    Param("fix_look", unit="appearance", choices=HOLD_LOOKS, start=HOLD_LOOKS[0],
          section="Stimuli/fixation point",
          label="Fixation point shape",
          help="The fixation point's shape while the animal holds it, before the go."),
    Param("fix_act_look", unit="appearance", choices=ACT_LOOKS, start=ACT_LOOKS[1],
          section="Stimuli/fixation point",
          label="Fixation shape at go",
          help="The fixation point's shape from the go on, which tells the animal to act."),
    Param("fix_size", unit="deg", start=0.3, section="Stimuli/fixation point",
          label="Fixation point size",
          help="How wide the fixation point is, in degrees."),
    Param("fix_act_size", unit="deg", start=0.3, section="Stimuli/fixation point",
          label="Fixation size at go",
          help="How wide the fixation point is from the go on, in degrees."),
    Param("fix_hole", unit="deg", low=0.0, start=0.15, section="Stimuli/fixation point",
          label="Fixation ring hole",
          help="How wide the hole is where the fixation point is a ring, in degrees."),
    Param("fix_act_hole", unit="deg", low=0.0, start=0.15, section="Stimuli/fixation point",
          label="Fixation ring hole at go",
          help="How wide the hole is where the fixation point is a ring from the go on, in "
               "degrees."),
    Param("fix_color", unit="appearance", choices=HOLD_HUES, start=HOLD_HUES[0],
          section="Stimuli/fixation point",
          label="Fixation point hue",
          help="The fixation point's hue, one of the four colors; with no saturation it is gray."),
    Param("fix_act_color", unit="appearance", choices=ACT_HUES, start=ACT_HUES[0],
          section="Stimuli/fixation point",
          label="Fixation hue at go",
          help="The fixation point's hue from the go on; with no saturation it is gray."),
    Param("fix_saturation", unit="fraction", low=0.0, high=1.0, start=0.0,
          section="Stimuli/fixation point",
          label="Fixation point saturation",
          help="How much of its hue the fixation point shows, as a percent, from gray to full.",
          percent=True),
    Param("fix_act_saturation", unit="fraction", low=0.0, high=1.0, start=0.0,
          section="Stimuli/fixation point",
          label="Fixation saturation at go",
          help="How much of its hue the fixation point shows from the go on, as a percent.",
          percent=True),
    Param("fix_luminance", unit="cd/m2", high=80.0, start=40.0, why=WHITE,
          section="Stimuli/fixation point",
          label="Fixation point brightness",
          help="How bright the fixation point is, in cd/m²."),
    Param("fix_act_luminance", unit="cd/m2", high=80.0, start=40.0, why=WHITE,
          section="Stimuli/fixation point",
          label="Fixation brightness at go",
          help="How bright the fixation point is from the go on, in cd/m²."),
)
