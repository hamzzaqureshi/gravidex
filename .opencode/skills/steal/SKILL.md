---
name: steal
description: "Creative method adapted from Austin Kleon's Steal Like an Artist: keep a swipe file, trace a family tree of influences, combine several sources, transform them and credit them. Use to gather or develop ideas, map influences, check that a concept is not a copy, or cut scope. Triggers: steal, remix, influences, swipe file, idea bank, lineage, originality."
license: MIT
---

# Steal Like an Artist

Study what exists, keep what matters, combine it, change it, and give credit.
"Steal" means learn how a work functions. It never means to copy it or hide its source.

## Rules

1. Follow the project's own rules first. Where they say to ask, ask.
2. The user decides. Present each idea as a proposal.
3. Record the source of each idea. Never remove credit.
4. Use three or more unrelated influences for one idea.
5. Take the mechanism, not the surface.
6. Never present an invented fact or influence as real.

## Loop

| Step | Do this | Record |
|---|---|---|
| 1. Collect | Add what catches your attention to the swipe file. Store links and notes. | Source, date, one line on why |
| 2. Trace | Pick one creator. Study them. Then study the people that creator learned from. | Family tree |
| 3. Name the mechanism | State why the work functions, in one sentence. | Learn |
| 4. Combine | Join mechanisms from unrelated sources. | Which sources |
| 5. Transform | Change it to fit this project. Name what you will not take. | Transform, do not take |
| 6. Subtract | Remove parts until only the core stays. Set one firm limit. | The limit and the cut list |
| 7. Make | Build the smallest thing that tests the idea, if the project allows it. | What you saw |
| 8. Share | Show work and process. Ask the user before you publish anything. | Feedback |

## Output for one idea

```text
Idea:
Influences (3 or more, with source):
Learn:
Transform:
Do not take:
Cut:
Open question for the user:
```

## Good theft and bad theft

| Good | Bad |
|---|---|
| Honor the source | Degrade it |
| Study it | Skim it |
| Take from many | Take from one |
| Credit it | Present it as yours |
| Transform it | Copy its recognisable look |

## Tool

`scripts/artist.py` stores ideas, a lineage tree and a log in `.artist/` in the current folder.
Run it only where the project allows new files. It needs Python and no packages.

```bash
python3 scripts/artist.py --help
```

The `audit` command counts keywords. Treat its score as a reminder, not as proof of originality.
If the project already has an idea bank or ledger, use that and skip the tool.

## References

- [principles.md](references/principles.md): the ten principles, each with an action, and the sources.
- [CREATIVE-LINEAGE-AND-INFLUENCE.md](references/CREATIVE-LINEAGE-AND-INFLUENCE.md): how to map influences.
- [ORIGINALITY-AUDIT-AND-ATTRIBUTION.md](references/ORIGINALITY-AUDIT-AND-ATTRIBUTION.md): originality review.
- [PROTOTYPING-AND-CONSTRAINTS.md](references/PROTOTYPING-AND-CONSTRAINTS.md): limits and small tests.
- [IDEA-BANK-AND-CAPTURE.md](references/IDEA-BANK-AND-CAPTURE.md): capture habits.
- [OPERATING-SYSTEM.md](references/OPERATING-SYSTEM.md): the long form. Read only the section you need.
