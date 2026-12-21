# Reader Zero

[简体中文](README.zh-CN.md) · [Skill](skills/reader-zero/SKILL.md) · [Reader trials](evidence/README.md)

A skill for **Codex and Claude Code** that edits your README and tests it with a fresh reader who hasn't seen your code.

What would you cut from this example?

> This is a little script that takes the first nonblank line of a note as its title. What it does is find the first line that isn't blank. That's the title it gives you.
>
> I wanted a title for every note. For a while I had fourteen notes called Tuesday.

The first paragraph says the same thing three times. Cut two sentences. Keep the joke. If you put dates above your titles, you just learned why this script will disappoint you.

In [our editing exercise](examples/first-line/README.md), three independent AI readers saw three different edits. All three picked the Tuesday line to keep. All three could explain why changing the real title would make no difference.

## Try it on your README

From your project directory, install with [Skills CLI](https://github.com/vercel-labs/skills) and Node.js. Keep only the agent names you use.

```sh
npx skills add HaoPan036/reader-zero --skill reader-zero -a codex claude-code
```

Start a new session in that project. For a first pass, ask for a review without edits.

**Codex**

```text
$reader-zero Read my README as a new user. Where would you get stuck?
Show me the smallest fix. Leave the file alone.
```

**Claude Code**

```text
/reader-zero Read my README as a new user. Where would you get stuck?
Show me the smallest fix. Leave the file alone.
```

You should get the passage, the decision a reader might get wrong and a suggested edit. If the page already works, the most useful answer may be a sentence worth keeping.

The [instructions](skills/reader-zero/SKILL.md) are in Chinese. Ask in either language. The optional sampling script uses Python 3 and its standard library.

## Why a separate reader?

Once you've read the source, you can't tell whether you learned a detail from the README or filled it in yourself.

In one trial a reader found every file containing `v2.0` and skipped the one containing `v2X0`. Their command worked. They also told us they already knew how to escape the dot. The README had never taught them that step. **A passing example can hide a missing explanation.**

Ask for an independent test when you need that distinction.

```text
$reader-zero Run an independent reader test. Give the reader only the README.
Ask them to adapt the example to a new input. Check their steps against the project.
```

Look for **independent test** or **self-review** in the report. An independent test needs another reader or a separate agent context. The report says what the reader saw, shows their prediction alongside the evaluator’s result and flags any step the reader filled in. [How the test works](skills/reader-zero/references/reader-test.md)

## When to edit

- **Leave it alone** when the reader can already decide and act. A personal aside can do more work than a paragraph of instructions.
- **Patch one passage** when you can name the mistake it causes. In a cities dataset, “one row per city” invites a bad count. Two records can describe the same place.
- **Rewrite** when the page leads people to the wrong task. Show the trade-off behind the design where the reader has to make a choice.

For a rewrite, try `$reader-zero Look at today's top GitHub Trending README. Rewrite mine using only what helps my readers.` In Claude Code use `/reader-zero`.

## What happened in testing?

One reader took “one row per city” literally. After an edit, a new reader could explain how counting rows would count Köpenick twice. That correction cost 353 bytes.

Across eight open-source projects, the second batch of edits was **1.3% longer** than the first. In both exercises that explicitly asked for a shorter README, the earlier version cut more.

[Read the 31 AI reader observations](evidence/README.md) or compare the [original](examples/first-line/README.md), [first edit](examples/first-line/before.md), [second edit](examples/first-line/after.md) and [follow-up](examples/first-line/follow-up.md). The trials describe historical drafts. They don't measure human preference.

[MIT](LICENSE)
