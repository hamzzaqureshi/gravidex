> Source: `cursor/plugins@6e5454d` (`pstack/skills/reframe/SKILL.md`, MIT)

# Reframe

Teach the operator the exact expert vocabulary for what they are building, borrow precise terms from neighboring fields that solved the same problem shape, and rewrite their description with those words.

Start from the operator's real files, code, and description, not from a generic summary.

## Step 0: Disambiguate First

If the description could name more than one distinct problem, list the 2 or 3 candidate problems before teaching terms:
- Give the one exact term that names each candidate problem.
- State the concrete sign that tells each candidate apart from the others.
- Pick the most likely candidate, explain why, and proceed with its vocabulary.

## Steps

1. **Core domain terms (8 to 12 terms):** Rank them by how much each term changes what gets built. For each term, provide:
   - The term and its meaning in one plain sentence.
   - The exact part of the operator's description or code it names.
   - One real project, paper, or system that uses the term that way, with a verified link.
   - What using that term lets the operator ask an agent for.
2. **Neighboring fields (2 to 3 fields):** Pick fields that solved the same shape of problem under different names. For each field, state:
   - What carries over directly.
   - Where the analogy breaks down.
   - Which useful terms come back from that field.
3. **Blind spots:** Name the important constraints or failure modes the operator did not mention yet.
4. **Reframed description:** Rewrite the operator's original description using the exact new vocabulary.

## Integrity Rules

- Open and check every cited link to confirm it actually uses the term in that sense.
- Cut any citation you cannot verify.
- Keep it tight and direct. Zero padding.
