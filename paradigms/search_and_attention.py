"""**Search and attention**, a paradigm of this library: its declaration, which runs nothing.

A paradigm groups tasks (wl-xcon's `docs/superpowers/specs/2026-12-02-paradigms-design.md`, §5.2): a
task names one home paradigm and may be also in others, and wl.works gives each paradigm a page. Its
text is the fields below, which `wlx describe` publishes in `tasks/index.json`; this docstring is
for the file's reader and is not published. What a task of the paradigm imports lives in `parts/`,
never here.

**Its summary and description are a draft, awaiting the PI's approval** (wl-xcon's paradigms plan,
Ruling 8, shown to him at that plan's Task 15 before this repository's `paradigms` branch merges).
They are his planner's words for this paradigm and nothing added: the one line his paradigm
planner holds for it as its shared trial (`paradigm-tree-seed.json` and `paradigm-tree-v26.json`,
unchanged between them; the planner marks that field a draft). The planner holds no longer text,
so the summary and the description are the same sentence until he writes one. Its title is the
planner's name, which he kept on 2026-12-02 (the paradigms design, answer 10). `knowledge` and
`design_considerations` start empty, until written (§5.2).
"""

from wl_xcon.library import Paradigm

#: The one line the PI's planner holds for this paradigm, its shared trial.
SHARED = "Fixate, then find or attend to what the display or a cue singles out."

PARADIGM = Paradigm(
    name="search_and_attention",
    title="Search and attention",
    summary=SHARED,
    description=SHARED,
    designed_by=("Jake Westerberg",),
)
