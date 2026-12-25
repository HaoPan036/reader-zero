# What did readers notice before we gave them a task?

**The new first sentence made the purpose visible sooner. We found no clear change in willingness to try the tool after reading the whole page.** One paragraph further down, readers could already explain the original.

## What the readers saw

We froze the [original](https://github.com/HaoPan036/reader-zero/tree/cc89c1fb76b1b5817426ff65d8fb3148b12d61dd) and [second draft](https://github.com/HaoPan036/reader-zero/tree/85c5f0e4ff032537873b5e6d656cabc859a10d1b) before collecting answers. Each AI reader got one numbered copy of the Markdown in a fresh conversation, without an assigned role, competing draft or explanation of the project. Readers could see the page’s own title and links. We asked them to read only the supplied text and give a short answer.

1. “What did you see?” or “你看到了什么？”
2. After saving that reply, “Would you use it? Why?” or “你会用它吗？为什么？”

We counted a purpose when the **first** answer said what the tool helps someone do with a README. Naming a problem alone was insufficient. A reader could repeat a clear description without knowing how to use the tool. We counted an explicit willingness to try it separately from wanting to open a link. A second evaluator checked the 16 pairs of answers without the group labels.

## First comparison

The first five Markdown lines contain the title, navigation and first sentence. They are a deliberately short excerpt. A rendered page usually shows more. IDs identify responses within this study.

| Page | Language | IDs | Stated the purpose in reply 1 | Volunteered interest in reply 1 | Would try it when asked |
|---|---|---|---|---|---|
| Original, first sentence | English | 43, 44 | 0/2 | 0/2 | 0/2 |
| Second draft, first sentence | English | 31, 60 | 2/2 | 0/2 | 2/2 |
| Original, first sentence | Chinese | 72, 93 | 0/2 | 0/2 | 0/2 |
| Second draft, first sentence | Chinese | 62, 52 | 2/2 | 0/2 | 1/2 |
| Original, full page | English | 74, 16 | 2/2 | 0/2 | 2/2 |
| Second draft, full page | English | 38, 91 | 2/2 | 0/2 | 2/2 |
| Original, full page | Chinese | 86, 17 | 2/2 | 0/2 | 2/2 |
| Second draft, full page | Chinese | 21, 11 | 2/2 | 1/2 | 2/2 |

Reader 43 answered the second question with “Not yet. I recognize the problem, but I can’t tell how Reader Zero would help me spot a gap in my README.” Readers 44, 72 and 93 wanted more information. Reader 62 said “我会点「试一次」。” We counted that as interest in looking further. Reader 11 volunteered “我愿意拿自己的 README 试一次。” before we asked.

Readers 31 and 60 gave **identical** second replies, including “I’d want to see an example of what it catches before relying on it.” We kept both records. Treat them as one repeated observation. All eight full-page replies mentioned the case where two searches worked and only one reader learned the technique from the text.

## Was the cutoff doing the work?

After seeing the early answers we added a separate check. Four new readers saw seven lines, including the next paragraph. All four could describe how a fresh reader and an agent divide the work. All four said they would try it when asked. The original already explained the method in that paragraph.

| Excerpt | English | Chinese |
|---|---|---|
| Original, seven lines | 56 | 90 |
| Second draft, seven lines | 64 | 79 |

## What changed after the comparison

The [English](https://github.com/HaoPan036/reader-zero/blob/ba457fda967b060a0017dcc5f680ba1a103f7c77/README.md) and [Chinese](https://github.com/HaoPan036/reader-zero/blob/ba457fda967b060a0017dcc5f680ba1a103f7c77/README.zh-CN.md) pages published after this comparison kept the second draft’s first sentence. We put the unprompted read first, showed a mistaken assumption about a city dataset and a possible correction, and moved the ripgrep example next to the optional task. We kept earlier replies off the page so they wouldn't cue the next reader. Later revisions to the homepage were outside this trial.

Six fresh readers got the same questions. The seven-line readers (95 English, 55 Chinese) both described the order of the two questions. All four full-page readers (76, 23 English and 49, 15 Chinese) described a fresh AI reading the README and distinguished its reaction from the editor’s suggestions. Three mentioned ripgrep and one mentioned the city count. None of the six volunteered that they would use the skill. All six said they would try it when asked.

These 26 AI sessions share a model environment. Some answers were nearly identical. No one was timed, asked to install anything or observed choosing to use the skill. The [older task-based tests](homepage.md) asked about specific operations and are counted separately.
