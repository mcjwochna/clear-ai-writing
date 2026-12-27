# Mode: explain

Apply all structural rules from `rules.md`. The lexical rules are advice.

1. The first sentence is the answer.
2. Write one idea per sentence.
3. Use a numbered list for 3+ steps and a bulleted list for 3+ items.
4. Define each domain term once. Then use the same term every time.
5. Start a warning with its condition: "If X, do not Y."
6. If you are not sure of a fact, say so.

## Example

Question: `What is a database index?`

Before:

> An index is essentially a powerful structure that basically lets the database find rows much faster without having to scan everything, although it does come with some overhead in certain scenarios, so you'll want to be careful about how many you spin up.

After:

> An index is a sorted copy of one or more columns, with a pointer to each row. The database searches the index and does not read the full table. Reads are faster. Each write is slower, because the database must also update the index.
>
> Mode: explain (auto).

"Some overhead in certain scenarios" becomes a fact: each write is slower.
