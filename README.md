# Reader Zero

[简体中文](README.zh-CN.md) · [Quick start](#quick-start) · [Reader trials](evidence/README.md) · [Skill](skills/reader-zero/SKILL.md)

**What did your README teach, and what did the reader already know?**

Reader Zero is a README editing skill for **Codex and Claude Code**. In an independent test, a separate agent or person sees only the README and a task with a new input. They predict what to do and what will happen. Your coding agent tries their steps and reports the gap.

In [one ripgrep trial](evidence/README.md), two AI readers found the same three files containing `v2.0`. One draft taught the reader to use `-F` for a literal match. The other reader already knew to write `v2\.0` to avoid matching `v2X0`. **Both commands worked. One reader had to supply a missing step.**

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

Start a new session in that project. Type `$reader-zero` in Codex or `/reader-zero` in Claude Code, then add this request in the same message.

```text
Run an independent reader test. Give a fresh reader only the README and a task
that changes one input in the example. Check their prediction against the project.
Show me the first step they had to guess and suggest the smallest fix. Don't edit files.
```

For a quick self-review, ask “Where might a newcomer get stuck? Suggest a fix without editing the README.” The [skill instructions](skills/reader-zero/SKILL.md) are in Chinese. You can ask in English or Chinese. The optional sampling script uses Python 3.

## Was the test independent?

You can ask from one chat. Check that the report identifies **a separate reader who saw only the page and the task**. Look for their prediction, the actual result and anything they already knew. Asking the same agent to imagine being new is a self-review.

If your agent can't isolate a reader, the report should say **self-review**. To finish the test yourself, give a colleague or a new chat outside the project just the shareable README and the task. Bring the answer back to your coding agent for verification. [Test method](skills/reader-zero/references/reader-test.md)

## Where it fits

[better-readme](https://github.com/tommy0103/better-readme-skill) audits how a page leads readers from purpose to usage. [PerfectREADME](https://github.com/huazilab/PerfectREADME) walks through a first result from a fresh checkout. Use Reader Zero when the example works and you want to know whether a newcomer can adapt it.

**Sometimes the best edit is to leave a sentence alone.** Take this line from a [sample script](examples/first-line/README.md) that turns the first nonblank line of a note into its title.

> I wanted a title for every note. For a while I had fourteen notes called Tuesday.

If you put dates above your titles, you just learned why the script will disappoint you. Three AI readers saw three different edits. All three wanted to keep the joke.

**Patch one passage** when it causes a specific mistake. One reader took “one row per city” literally. After an edit, a new reader could explain why counting rows would count Köpenick twice. The correction cost 353 bytes.

**Rewrite** when the page leads people to the wrong task. Show the design trade-off where the reader has to choose. For inspiration, try `$reader-zero Look at today's top GitHub Trending README. Rewrite mine using only what helps my readers.`

[Explore 31 AI reader observations across eight projects and a synthetic example](evidence/README.md) or compare the [original](examples/first-line/README.md), [first edit](examples/first-line/before.md), [second edit](examples/first-line/after.md) and [follow-up](examples/first-line/follow-up.md). The second batch of edits was 1.3% longer across the eight projects. These historical trials don't measure human preference.

[MIT](LICENSE)
