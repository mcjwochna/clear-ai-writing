# clear-ai-writing

A [Claude Code](https://code.claude.com/docs/en/skills) skill that rewrites text so that it has one possible reading.

AI agents follow instructions literally. If a prompt, a tool description or an error message has two readings, the agent picks one and does not tell you. This skill removes the second reading, or shows it to you.

## Example

**Before**

> The upload could not be completed successfully due to an unexpected error; please reach out to the admin and/or retry later, as the issue may potentially be caused by a network problem.

**After** `/clear-ai-writing strict`

> The upload failed because of an unexpected error. A network problem may have caused the error. Contact the admin, try again later, or do both.

The word "may" stays. The skill does not change a guess into a fact.

It also finds problems that a style checker cannot see:

> Conflict: "Always answer in the user's language" vs "Reply in English only". The author must choose.

![An instruction for an AI agent on the left. On the right, the rewritten text, one conflict and one unclear word](docs/in-action.jpeg)

*Illustration, fictional example.*

## Install

You need Claude Code and Python 3.

```bash
git clone https://github.com/mcjwochna/clear-ai-writing ~/.claude/skills/clear-ai-writing
```

Start a new Claude Code session and type `/clear-ai-writing`. Claude Code may ask for permission to run the linter.

## Use

| Command | Use it for | Result |
|---|---|---|
| `/clear-ai-writing strict <text>` | Prompts, tool descriptions, error messages, runbooks | The rewritten text, all rules |
| `/clear-ai-writing flavored <text>` | READMEs, PR descriptions, documentation | The rewritten text, lighter rules |
| `/clear-ai-writing explain <question>` | Technical questions | A short, clear answer |
| `strict+diff` or `flavored+diff` | A review of the changes | The rewritten text and a table of changes |

If you do not name a mode, the skill picks one and reports it.

## How it works

1. **Rules:** a short set of rules based on Simplified Technical English, the controlled language of aircraft maintenance manuals.
2. **Linter:** a Python script finds long sentences, phrasal verbs, marketing words and other patterns. It needs no packages and no network.
3. **Meaning check:** the model compares facts, conditions and hedges with the source. It reports conflicts and unclear words, and the author decides.

You can also run the linter alone:

```bash
python3 scripts/ste-lint.py README.md
```

## Tests

```bash
python3 scripts/ste-lint.py --selftest
python3 evals/run.py
```

The second command runs 8 fictional cases with the `claude` command and uses your Claude plan or API credits. On 27 December 2026, all 8 cases passed in 3 rounds with Claude Sonnet and Python 3.11 on Windows. The checks cover form, not meaning. Model output changes between runs, so your result can differ.

## Limits

- The skill supports English only.
- It is not certified ASD-STE100, and it does not include the official dictionary.
- The style is flat on purpose. Do not use it for CVs, marketing or creative text.
- It cannot add substance to a text that says nothing.

## Credits

This is a personal project by Maciej Wochna. It builds on [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) by Dustin Yuchen Teng (MIT).

**From the original project:** the linter, the first version of the rule tables, and the strict and flavored modes.

**What I added:**

- The explain mode and the automatic choice of a mode.
- The meaning check, with `Conflict:` and `Ambiguous:` lines for the author.
- Output shapes for each type of text, for example an error message or a runbook.
- Linter rules for plain words, more phrasal verbs and more action nouns.
- The fictional examples, and the evals that run the skill with a real model.

## License

[MIT](LICENSE)
