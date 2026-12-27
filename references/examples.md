# Examples

All examples are fictional.

## Agent rule (`strict`)

Before:

> Always answer in the user's language. Responses should be concise. When citing the handbook, quote the full paragraph so that nothing gets lost. Reply in English only.

After:

> Answer in the language of the user. Your answers should be short. If you cite the handbook, quote the full paragraph. Then no information is lost. Reply only in English.
>
> Conflict: "Always answer in the user's language" vs "Reply in English only". The author must choose.
> Mode: strict (auto).

The linter finds no problem in the source. Only the meaning check finds the conflict.

## Tool description (`strict`)

Before:

> This tool can be utilized to fetch the relevant rows from the orders table. It's a powerful way of getting data; the date filter is optional but recommended, otherwise it may return a lot of results which is slow.

After:

> Reads the relevant rows from the orders table. The date filter is optional, but you should set it. Without a date filter, the tool may return many rows. Then the call is slow.
>
> Ambiguous: "relevant" can mean rows that match the filter, or rows that the agent selects. The author must choose.
> Mode: strict (auto).

## Error message (`strict`)

Before:

> The import could not be completed successfully due to an unexpected error; please reach out to support and/or retry later, as the issue may potentially be caused by a temporary connection problem.

After:

> The import failed because of an unexpected error. The cause may be a temporary connection problem. Try again later, or contact support.
>
> Mode: strict (auto).

"May" stays. The cause does not become a fact.

## Runbook step (`strict`)

Before:

> In case the nightly backup hasn't finished by 6 AM, the engineer should check the free disk space and, if the disk is full, delete the old logs, kick off the backup again and tell the team.

After:

> If the nightly backup is not complete at 6 AM, the engineer should check the free disk space. If the disk is full, the engineer should do these steps:
>
> 1. Delete the old logs.
> 2. Start the backup again.
> 3. Tell the team.
>
> Mode: strict (auto).

## PR description (`flavored`)

Before:

> This PR introduces a robust, seamless refactoring of the login flow — basically we've moved token handling into a shared module, which should significantly improve maintainability.

After:

> This PR changes the login flow. We moved the token code into a shared module. The change should make the code much easier to maintain.
>
> Mode: flavored (auto).

## Diff table (`strict+diff`)

Input: `Upon completion of the upload, the execution of the report should be carried out by the operator.`

> After the upload completes, the operator should run the report.
>
> | Rule | Original | Simplified |
> |---|---|---|
> | Verb for an action | "Upon completion of the upload" | "After the upload completes" |
> | Verb for an action | "the execution of the report" | "run the report" |
> | No phrasal verbs | "be carried out" | "run" |
> | Active voice | "be carried out by the operator" | "the operator should run" |
>
> Mode: strict+diff (explicit). 4 changes.
