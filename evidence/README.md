# What did the readers get from the README?

Two readers predicted the same three matches for a ripgrep search. Reader 34 used `-F` from the draft to match a literal dot. Reader 17 escaped the dot using regex knowledge the draft assumed. Checking just the filenames would have missed that difference.

These **31 independent AI responses** come from earlier trials that informed Reader Zero. They cover 16 full drafts and eight openings in the main comparison, four drafts explicitly edited for brevity and three follow-ups. They tell us what readers of those drafts could explain. They do not measure the performance of the public release.

For our own English and Chinese homepages, compare [what readers noticed without a task](blind.md) with [how they answered specific setup questions](homepage.md).

## Eight projects, one editing brief

Writers started with the same pinned README and project materials for each pair. The brief asked them to help a newcomer understand the tradeoffs and try the project while keeping the author's voice. **Before** is an archived edit. **After** is a fresh edit under revised guidance. **Original** is the upstream file.

Sizes count raw Markdown bytes, including links and code. Each ID pair lists Before first. An opening covers the first 12 Markdown lines. The [trial data](trials.json) pairs every ID with a reading task and an observation.

| Source | Original | Before | After | Full IDs | Opening IDs |
|---|---:|---:|---:|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep/blob/669cb4c755db20b26c3af3d923c042ae224c7496/README.md) | 21,517 | 22,047 | 21,855 | 34 / 17 | 59 / 81 |
| [micrograd](https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/README.md) | 3,009 | 2,931 | 3,162 | 75 / 23 | 36 / 91 |
| [p-limit](https://github.com/sindresorhus/p-limit/blob/a8a6fbec4e0e866d6d779b10889bb4f5567e70eb/readme.md) | 5,418 | 5,826 | 6,167 | 52 / 48 | 94 / 21 |
| [world-cities](https://github.com/datasets/world-cities/blob/5fc1b642bd00762ff72e2b134fa7bfb265fb0519/README.md) | 7,049 | 7,092 | 7,049 | 47 / 63 | 39 / 84 |
| [pretty-bytes](https://github.com/sindresorhus/pretty-bytes/blob/a35ed21bb4169c0bf40942ffa2987a06b8cd2854/readme.md) | 6,977 | 6,977 | 6,977 | 66 / 56 | — |
| [escape-string-regexp](https://github.com/sindresorhus/escape-string-regexp/blob/a7f7dabaf336bda98d2166848af15d9168b10bcf/readme.md) | 1,155 | 1,155 | 1,155 | 61 / 73 | — |
| [hyperfine](https://github.com/sharkdp/hyperfine/blob/c5161524980522320c7d3425e714cc0965a869a5/README.md) | 17,214 | 17,012 | 17,402 | 68 / 35 | — |
| [MarkupSafe](https://github.com/pallets/markupsafe/blob/4e111271b1494995708a9e878a10829b5e10c7ba/README.md) | 1,695 | 1,688 | 1,782 | 19 / 27 | — |
| **Total bytes** | **64,034** | **64,728** | **65,549** | | |

The After drafts totaled 821 bytes more than the Before drafts. Two drafts got shorter, four grew and two stayed identical to the originals in both rounds.

- **ripgrep**. Reader 59 found literal search in the opening. Reader 81 learned which files get skipped. Both readers of the full drafts explained why search speed matters less as matches pile up. Each singled out a question the editor had added about bringing logs back.
- **micrograd**. Both opening readers noticed the original puppy joke. Reader 75 used calculus to explain the two contributions to a square's derivative. Reader 23 could also point to the draft's `a*b+a` example.
- **p-limit**. Readers 52 and 48 knew that clearing the queue could leave a caller waiting forever. Neither opening reader could set a cap. The extra 341 bytes in After showed no clear benefit on those questions.
- **world-cities**. After kept the upstream text. Reader 84 took the opening to mean one city per row. Readers 47 and 63 used GeoNames IDs to distinguish records.
- **pretty-bytes**. Both readers picked the original rounding example. They explained why 1005 and 1125 round in opposite directions after conversion.
- **escape-string-regexp**. Both readers picked the original unicorn price example. Both showed how adding an ordinary letter after a regex escape can turn it into a control character.
- **hyperfine**. Both readers liked the way the naming story saves the unit of time, the second, for the last line. Four busy cores could explain eight CPU seconds in two elapsed seconds. Sleeping alone could not.
- **MarkupSafe**. Both edits fixed the case of `Hello` and kept the interactive example. Both readers picked the two identical outputs that show why calling `escape` again cannot undo misplaced trust.

## Two separate requests to shorten

Both writers in each pair started from the original again. First Line was a synthetic note-title script. These drafts are excluded from the totals above.

| Source | Original | Before | After | Full IDs |
|---|---:|---:|---:|---|
| [micrograd](https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/README.md) | 3,009 | 2,069 | 2,309 | 62 / 49 |
| First Line (synthetic) | 1,267 | 770 | 883 | 87 / 22 |

Before was shorter on both tasks. Both micrograd readers distinguished the derivative of `x*x` from that of `x*b` when the two independent inputs equal 2. Both First Line readers explained why a date hides the real title and picked the original joke about fourteen notes named Tuesday.

## Three follow-ups

New writers revisited only these cases after feedback. Each **Follow-up** started from the same original. A new reader answered the same full-text question.

| Task | Follow-up bytes | ID | What the reader noticed |
|---|---:|---:|---|
| world-cities, improve | 7,402 | 28 | Filtering for `Q521521` returns two records for Köpenick. Counting rows counts one place twice. |
| micrograd, shorten | 2,208 | 43 | A newly written line about cancellation drew attention to nonzero gradients behind a zero result. |
| First Line, shorten | 874 | 78 | The Tuesday joke survived. A blank date line lets the title through. An entirely blank file produces no output. |

The follow-ups cut about 27% from micrograd and 31% from First Line. Both were still longer than Before. The world-cities revision added 353 bytes over After. Reader 28 saw the full draft. The 31 responses here include no opening-only retest of this revision.

## What the comparison can tell us

Each reader saw one draft or opening, without version labels, competing drafts, editing instructions or scoring criteria. Readers could identify a detail worth keeping or say none stood out. Images appeared as filenames and alt text. Two reviewers first examined the originals to help distinguish retained details from new writing.

Writers differed across rounds. With one AI response per draft and reading scope, these observations cannot establish human preferences or isolate the effect of a change in guidance. Historical checks covered selected examples and data. The hyperfine checks used source and flags only.

You can check the byte totals in [trials.json](trials.json) and inspect the upstream originals. The [synthetic example](../examples/first-line/README.md) includes all three edits. The third-party drafts and raw responses are omitted, so these files alone cannot reproduce the readings.
