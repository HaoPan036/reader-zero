# Reader Zero

[简体中文](README.zh-CN.md) · [Quick start](#quick-start) · [Reader trials](evidence/README.md) · [Skill](skills/reader-zero/SKILL.md)

**Reader Zero helps you cut stock phrases from your README and tell readers what your project does in the first few lines.**

It’s a writing skill for Codex and Claude Code. “Manage your notes with ease” could describe dozens of apps. The opening line of [First Line](examples/first-line/README.md) tells you exactly what to expect.

> This is a little script that takes the first nonblank line of a note as its title.

You can also give a fresh AI reader just the opening. Hear what they think the project does, then ask whether they’d use it and why.

[One AI reader skimmed the introduction to a dataset of cities](evidence/README.md) and thought each row was a city. Counting rows would count Köpenick in Berlin twice.

Reader Zero shows you the reader’s words separately from its suggested edits. Here’s a note you could add above that table.

> Each row is a GeoNames record. One place can have several records, so counting rows can overstate the number of places.

## Quick start

With Node.js installed, run the command for your agent in the project you want to review.

**Codex**

```sh
npx skills add HaoPan036/reader-zero --skill reader-zero -a codex
```

**Claude Code**

```sh
npx skills add HaoPan036/reader-zero --skill reader-zero -a claude-code
```

[Skills CLI](https://github.com/vercel-labs/skills) installs the skill under `.agents/skills/` for Codex or `.claude/skills/` for Claude Code and writes `skills-lock.json`. To install for both, use `-a codex claude-code`. Your README stays untouched.

Start a new session in that project. Paste this into Codex. In Claude Code, replace `$reader-zero` with `/reader-zero`.

```text
$reader-zero Can you tell what my project does from the opening lines of
the README? Cut the filler and keep my voice. Show me the original and
your edit side by side. Leave my files unchanged.
```

You can ask in English or Chinese. The [instructions](skills/reader-zero/SKILL.md) are in Chinese. Only the optional sampling script needs Python 3.

## Could a newcomer follow the instructions?

Try an independent read. You can also supply your own example.

```text
$reader-zero Run a blind first read of the full README. Save both answers
verbatim. Then give the reader a new input. Ask which steps they learned
from the README and which they already knew. Check the safe steps in
a temporary copy and tell me what happened.
```

[Two AI readers used ripgrep to find `v2.0`](evidence/README.md). Both identified the right three files. One draft taught its reader to use `-F`. The other reader already knew to escape the dot in `v2\.0`. A newcomer searching for `v2.0` could get files containing `v2X0` too.

One sentence next to the example would help. **Use `rg -F 'v2.0'` to search for the exact text, since a dot normally matches any single character.**

## How do I explain why I built this?

The clearest explanation of why you built a project might be buried in a comment on the third draft. Give your agent that sentence.

```text
$reader-zero What I just said is why I care about this project. Rewrite
the README around it, then write a long launch post. Draw on things
that actually happened on the project and are OK to share.
```

In our [reading trials](evidence/README.md), an AI reader took one row to mean one city. The joke below about fourteen notes called Tuesday came from a writing exercise. It belongs in the example that explains how the script picks a title. We’d be making up a piece of our own history if we said those notes inspired Reader Zero.

## Found a launch post you like?

Send your agent the link with this request.

```text
$reader-zero Follow this launch post to the demo and README. What did the
author have to do by hand before? Now try my project's first example.
Can a reader see the change my opening promises?
```

Suppose a reading app promises offline access. Would a demo that ends while you’re still online convince you? Save one article, go offline, then try opening both that article and one you didn’t save.

## Can I run an independent test in one chat?

Ask your agent to start a subagent without your chat history. Inspect the assignment and reply in [Codex CLI](https://developers.openai.com/codex/subagents/) via `/subagents` or in the [Claude Code subagent transcript](https://code.claude.com/docs/en/sub-agents). If you can’t tell what context the reader inherited, use a fresh reader.

If the same agent plays both roles, label the result **self-review**. You can also give a colleague or a clean chat just the shareable README. Ask the [two questions](skills/reader-zero/references/reader-test.md) one at a time and bring their answers back.

## Where it fits

[better-readme](https://github.com/tommy0103/better-readme-skill) audits how a page leads readers from purpose to usage. [PerfectREADME](https://github.com/huazilab/PerfectREADME) walks through a first result from a fresh checkout. Use Reader Zero to hear what a newcomer takes away from the page or check how they’d adapt the example.

## What should survive an edit?

[This sample script](examples/first-line/README.md) turns the first nonblank line of a note into its title. Would you cut the next two sentences?

> I wanted a title for every note. For a while I had fourteen notes called Tuesday.

**Keep the joke.** If you put dates above your titles, you just learned why the script will disappoint you. All three AI readers wanted that line to stay.

**Patch one passage** when it causes a specific mistake. The edit to the cities guide added 353 bytes, including an example readers could filter themselves. A new reader could point to the two records for Köpenick and explain the double count.

**Rewrite** when the page leads people to the wrong task. Show the design trade-off where the reader has to choose. For inspiration, try `$reader-zero Use today's top GitHub Trending README to rethink my opening.`

[Blind tests of earlier drafts in English and Chinese](evidence/blind.md) · [Explore 31 AI reader observations across eight projects and a synthetic example](evidence/README.md) or compare the [original](examples/first-line/README.md), [first edit](examples/first-line/before.md), [second edit](examples/first-line/after.md) and [follow-up](examples/first-line/follow-up.md). The second round added 1.3% in bytes across the eight projects. Human preference remains untested.

[MIT](LICENSE)
