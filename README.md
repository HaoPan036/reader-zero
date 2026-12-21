# Reader Zero

[简体中文](README.zh-CN.md) · [Quick start](#quick-start) · [Reader trials](evidence/README.md) · [Skill](skills/reader-zero/SKILL.md)

**Reader Zero is a skill for Codex and Claude Code that finds the steps your README leaves newcomers to guess.**

Give a fresh AI reader just your README. Hear what they think your project does and whether they’d use it. To find a missing step, give them a new example and ask how they’d handle it. Your agent checks their steps in a clean copy.

[We asked two AI readers to find files containing `v2.0`](evidence/README.md). Both found the right files. Their explanations showed why. One draft taught its reader to use `-F` for a literal search. The other reader already knew to escape the dot in `v2\.0`.

A newcomer following the second draft could search for `v2.0` in ripgrep and get files containing `v2X0` too.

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
$reader-zero Run an independent reader test. Show the reader’s own words separately
from your suggestions. Leave my files unchanged.
```

To check the instructions, follow up with “Give the reader a new input. Ask for their steps and expected result, then verify safe steps in a temporary copy.” Pick the input yourself or let your agent choose.

You can ask in English or Chinese. The [instructions](skills/reader-zero/SKILL.md) are in Chinese. Only the optional sampling script needs Python 3.

## Can I run an independent test in one chat?

Ask your agent to start a subagent without your chat history. Inspect the assignment and reply in [Codex CLI](https://developers.openai.com/codex/subagents/) via `/subagents` or in the [Claude Code subagent transcript](https://code.claude.com/docs/en/sub-agents). If you can’t tell what context the reader inherited, use a fresh reader.

If the same agent plays both roles, label the result **self-review**. You can also give a colleague or a clean chat just the shareable README. Ask the [two questions](skills/reader-zero/references/reader-test.md) one at a time and bring their answers back.

## Where it fits

[better-readme](https://github.com/tommy0103/better-readme-skill) audits how a page leads readers from purpose to usage. [PerfectREADME](https://github.com/huazilab/PerfectREADME) walks through a first result from a fresh checkout. Use Reader Zero when the example works and you want to know whether a newcomer can adapt it.

## What should survive an edit?

[This sample script](examples/first-line/README.md) turns the first nonblank line of a note into its title. Would you cut the next two sentences?

> I wanted a title for every note. For a while I had fourteen notes called Tuesday.

**Keep the joke.** If you put dates above your titles, you just learned why the script will disappoint you. All three AI readers wanted that line to stay.

**Patch one passage** when it causes a specific mistake. One reader took “one row per city” literally. After an edit, a new reader could explain why counting rows would count Köpenick twice. The correction cost 353 bytes.

**Rewrite** when the page leads people to the wrong task. Show the design trade-off where the reader has to choose. For inspiration, try `$reader-zero Use today's top GitHub Trending README to rethink my opening.`

[Explore 31 AI reader observations across eight projects and a synthetic example](evidence/README.md) or compare the [original](examples/first-line/README.md), [first edit](examples/first-line/before.md), [second edit](examples/first-line/after.md) and [follow-up](examples/first-line/follow-up.md). The second round added 1.3% in bytes across the eight projects. Human preference remains untested.

[MIT](LICENSE)
