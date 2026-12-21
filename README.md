# Reader Zero

[简体中文](README.zh-CN.md) · [Quick start](#quick-start) · [Reader trials](evidence/README.md) · [Skill](skills/reader-zero/SKILL.md)

**A working command can hide a gap in your README.**

Reader Zero is a README editing skill for **Codex and Claude Code**. Ask your agent to pick a new input for an example, or supply one yourself. For an independent test, a fresh reader (another agent or a person) gets only the README and the task. They predict the steps and result. Your agent checks both in a clean copy.

In [one ripgrep trial](evidence/README.md), two AI readers found the same three files containing `v2.0`. One draft taught the reader to use `-F` for a literal match. The other reader already knew to write `v2\.0` to avoid matching `v2X0`. Both commands worked.

Ask both readers **“Which line told you to do that, and what did you work out yourself?”**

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
$reader-zero Run an independent test. Give a separate reader only the README and a task
with a new input. Ask for their steps, expected result and evidence from the text.
Show me their task and answer. Verify safe steps in a temporary copy.
Flag anything you can't verify.
Suggest the smallest fix, if needed. Leave my project unchanged.
```

For a quick review, try `$reader-zero Where would a newcomer get stuck? Suggest a fix without editing the README.` You can ask in English or Chinese. The [instructions](skills/reader-zero/SKILL.md) are in Chinese. Only the optional sampling script needs Python 3.

## Can I run an independent test in one chat?

Ask your agent to start a subagent without your chat history. Inspect the assignment and reply in [Codex CLI](https://developers.openai.com/codex/subagents/) via `/subagents` or in the [Claude Code subagent transcript](https://code.claude.com/docs/en/sub-agents). If you can’t tell what context the reader inherited, use a fresh reader.

If the same agent plays both roles, the report should say **self-review**. For an independent answer, give a colleague or a clean chat outside the project just the shareable README and the task. Bring the prediction back to compare with the actual result. [Test method](skills/reader-zero/references/reader-test.md)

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
