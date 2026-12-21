# Could a new reader use Reader Zero?

These earlier trials gave readers specific tasks. See [the separate blind comparison](blind.md) for first impressions and stated interest.

Both early readers who saw only the opening remembered the fourteen notes called Tuesday. Neither could tell us who would test the README. We kept the joke in the editing section and opened with two people who found the same files for different reasons.

In the final round, both opening readers could explain why a successful command might still reveal a missing instruction. Both wanted to know whether they had to recruit someone. The full page explains how to ask for a separate reader and when to call the result a self-review.

## How we tested

Each draft went to six new AI readers in separate contexts. Three read English and three read Chinese. In each language, one saw the first 12 Markdown lines. Two saw the whole page, one with a Codex task and one with a Claude Code task. They received the text and a question, without the source, other drafts or evaluation criteria. We reused the same questions across drafts.

- **Opening.** What would you use this for if you already had a skill for structure and wording? What would you remember and try next?
- **Full page.** How would you install it and ask for a review without changing your README? An export works for the sample month, but another month gives an empty file. How would you investigate with one chat and no colleagues? What could you conclude?

The export problem was hypothetical. Readers wrote predictions. The evaluator checked the setup instructions separately.

## What changed

Each cell lists the English and Chinese response IDs, in that order. The links point to the exact repository snapshots.

| Draft | Opening | Codex | Claude Code | Finding |
|---|---|---|---|---|
| [Original](https://github.com/HaoPan036/reader-zero/tree/32839182051c375a4ec4f884dbbc85396584d92d) | 57 / 31 | 24 / 82 | 63 / 49 | All four full-page readers got the install command right. None named the lockfile. They asked how a reader could be independent within one chat. |
| [Show the test first](https://github.com/HaoPan036/reader-zero/tree/af0e38e201afc4c8c24a2348a68cd4a5dd594b97) | 15 / 26 | 97 / 68 | 42 / 70 | Both opening readers spotted the hidden role of prior knowledge. Both wanted to know how to uncover it. Full-page readers asked how to verify isolation and handle commands that write files. |
| [Ask for the reader's evidence](https://github.com/HaoPan036/reader-zero/tree/3b01e3c416e80f2bcff1dc186e8bb7248641cd58) | 34 / 79 | 86 / 38 | 21 / 52 | The full-page readers proposed checking the reader's conversation and testing in a temporary copy. Both opening readers wondered who chooses the new input. |
| [Clarify setup and verification](https://github.com/HaoPan036/reader-zero/tree/619add385c3310f7a411e889edd468e6473fc72a) | 76 / 14 | 48 / 67 | 29 / 92 | Asked separately who picks the input, both opening readers named both options. All four full-page readers named the install directory, lockfile and invocation. All four distinguished self-review from an independent test. |

## What we actually ran

- In three clean projects, we ran the Codex, Claude Code and combined installs with Skills CLI 1.12.1. The installed files matched the skill source. Each install wrote a lockfile and left the example README unchanged.
- In a small Git fixture, the literal and escaped searches each found three files. The unescaped pattern also picked up the file containing `v2X0`.
- Readers were AI agents answering from Markdown. We didn't measure live client behavior, human preferences or a rendered first screen. The 24 responses here are separate from the [31 earlier observations](README.md).

A reader transcript can reveal an accidental hint. It may still leave inherited context unclear. If you can't verify what the reader saw, report that uncertainty.
