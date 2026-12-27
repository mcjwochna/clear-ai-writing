# Rules

A paraphrase of the main writing rules in ASD-STE100 Simplified Technical English. The official dictionary is not free to redistribute, so this file has no word list. The rule tables are adapted from danyuchn/asd-ste100-skill (MIT, see `LICENSE`).

## Structural rules (enforce)

| Rule | Do | Do not |
|---|---|---|
| Active voice | "The agent deletes the file." | "The file is deleted by the agent." |
| One instruction per sentence | "Open the file. Read line 3." | "Open the file and read line 3, then check it." |
| Sentence length | Max 20 words in instructions, max 25 in descriptions. | Long chains of clauses. |
| No semicolons | Write two sentences. | Any semicolon. |
| No phrasal verbs | "Start the job." | "Spin up the job." |
| Verb for an action | "Analyze the log." | "Perform an analysis of the log." |
| Noun clusters | Max 3 nouns together. | "fuel pump inlet valve assembly" |
| Full sentences | Keep the subject, the verb and the article. | "Files not saved will be lost." (Which files?) |
| Simple verb forms | Infinitive, imperative, simple present, past or future. | "has been loaded", "is being created" |
| Same strength | "may have failed" stays "may have failed". | A hedge that becomes a fact. |
| Lists | Numbered for 3+ steps, bulleted for 3+ conditions or items. | A sequence hidden in one sentence. |
| Warnings | "If the job fails, do not restart it." | The condition at the end. |

### Who does the action

- **The source names the actor:** use that actor.
- **An instruction names no actor:** the reader is the actor. "The backup is to be taken" → "Take the backup". "The log should be checked" → "You should check the log".
- **A description names no actor:** keep the passive. "The file was deleted" stays. Do not invent an actor.

### When a compound tense can stay

Keep it when the simple tense loses information, for example the hedge "may have failed". For other cases, add a `Kept as-is:` line.

## Lexical rules (direction only)

| Rule | Do |
|---|---|
| One word, one meaning | Use one term for one thing. Do not change between "check", "verify" and "confirm". |
| Plainest word | "use", not "utilize". "start", not "initiate". |
| Domain terms | Keep necessary technical terms. Define an uncommon term once. |

## Scan checklist

1. One thing with several names.
2. Filler: "basically", "it is important to note that". Delete it, but keep may, might, should and about.
3. Nouns that hide an action: "perform an analysis of".
4. Marketing adjectives: seamless, robust, powerful. Delete them or give the measurement.
5. Ideas joined by semicolons, dashes or "and then".
6. Soft phrasal verbs: reach out, kick off, dive into.
7. Empty subjects: "There is a job that loads" → "A job loads".
