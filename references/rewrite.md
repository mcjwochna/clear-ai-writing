# Modes: strict, flavored, diff

**strict** = all structural and lexical rules. **flavored** = all structural rules. The lexical rules are advice.

## Steps

1. Read the source for meaning. List its facts, conditions, numbers, hedges and terms.
2. Run the linter on the source. Do the scan checklist in `rules.md`.
3. Find the container: the place where the text lives. It sets the shape of the output.

   | Container | Shape |
   |---|---|
   | Description field, commit subject | One paragraph. No list, no heading, no line break. |
   | Error message, alert | One paragraph. Keep placeholders byte for byte. |
   | System prompt, agent rule | Lists of conditions are allowed. Keep the headings. |
   | Procedure, runbook | A numbered list for 3+ steps. |
   | README, PR description, documentation | Paragraphs and lists as in the source. |

4. Read the example for that container in `examples.md`. Copy its shape, not its words.
5. Rewrite. Fix each violation. Keep the formatting of the source.
6. Check the meaning. Each fact, condition, number and hedge has the same strength. The rewrite has no new fact, actor, cause, step or advice.
7. Run the linter on the rewrite.
8. Output the rewritten text and the note lines. Nothing else: no introduction and no summary.

If the source needs no change, output `Already compliant. No changes.` and the note lines.

## Diff

Output the rewritten text, an empty line, a table `| Rule | Original | Simplified |`, and the note lines. Use one row for each change. Also use one row for each linter finding on the source. If you kept the text, write "kept" in the Simplified column.

## Common mistakes

| Thought | Reality |
|---|---|
| "Shorter is clearer, so I drop the 'may'." | A lost hedge is a different claim. |
| "I add the obvious next step." | That is a new fact. |
| "'Verify that X is Y' means X must be Y." | A check stays a check. |
| "This vague word means a condition, so I write the condition." | Keep the word and add an `Ambiguous:` line. |
| "Two rules conflict, so I keep the better one." | Keep both and add a `Conflict:` line. |
