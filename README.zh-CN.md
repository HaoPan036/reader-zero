# Reader Zero · 零号读者

[English](README.md) · [试一次](#试一次) · [试读记录](evidence/README.md) · [技能原文](skills/reader-zero/SKILL.md)

**Reader Zero 帮你删掉 README 里的套话，用自己的话让人一眼看懂项目能做什么。**

它是给 Codex 和 Claude Code 用的写作技能。「让笔记管理更轻松」用来介绍哪款笔记软件都行。[First Line](examples/first-line/README.md) 的开头就具体多了。

> First Line 把笔记的第一行非空文字当成标题。

你还可以请一个没看过项目的 AI 试读。先只给它看开头，听听它以为项目能做什么。记下原话，再问它愿不愿意用、为什么。

[有位 AI 读者看完一份城市数据集的介绍](evidence/README.md)，以为一行就是一座城市。照这个理解去数，柏林的 Köpenick 会被算两次。

Reader Zero 把读者的原话和修改建议分开给你看。比如，这里可以在表格旁加一句提醒。

> 每行是一条 GeoNames 记录。同一个地方可能有多条记录，直接数行会多算。

## 试一次

装好 Node.js，在你想审阅的项目目录里，选对应的命令运行。

**Codex**

```sh
npx skills add HaoPan036/reader-zero --skill reader-zero -a codex
```

**Claude Code**

```sh
npx skills add HaoPan036/reader-zero --skill reader-zero -a claude-code
```

[Skills CLI](https://github.com/vercel-labs/skills) 会把技能装进项目里的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code），并写入 `skills-lock.json`。两端都用就把末尾改成 `-a codex claude-code`。安装会保留原来的 README。

在这个项目里新开会话。用 Codex 可以直接粘贴下面这段话，用 Claude Code 就把开头的 `$reader-zero` 换成 `/reader-zero`。

```text
$reader-zero 帮我看看 README。只读开头，能看出项目是干什么的吗？
把套话删掉，保留我的口吻。直接给我看修改前后，先别改文件。
```

[技能说明](skills/reader-zero/SKILL.md)用中文写成，中英文都能提问。只有可选的取样脚本需要 Python 3。

## 想知道新手照着做会怎样？

可以另做一次独立试读。你也可以自己指定要试的例子。

```text
$reader-zero 找一位新读者试读 README 全文。先把两轮回答原样留好。
再换个输入，请读者写下操作步骤。每一步是 README 教的，还是自己本来就会的？
在临时副本里验证安全的步骤，告诉我结果。
```

[两位 AI 读者用 ripgrep 搜 `v2.0`](evidence/README.md)，都找对了三个文件。一位从文档里学会了加 `-F`，另一位自己知道要写成 `v2\.0`。如果直接搜 `v2.0`，连 `v2X0` 也会被找出来。

可以给示例加一句说明。**要原样搜索 `v2.0`，用 `rg -F 'v2.0'`。否则，点号会匹配任意单个字符。**

## 怎么写出自己做这个项目的原因？

有时改了好几稿，作者才在讨论里说出最想讲的那句话。可以把那句话交给助手。

```text
$reader-zero 我刚才说的才是我在意的事。请围绕它重写 README，
再写一篇发布长帖。用项目里确实发生过、可以公开的事来讲。
```

[试读时](evidence/README.md)，确实有位 AI 读者以为一行数据就是一座城市。下面那句「十四篇笔记都叫星期二」出自虚构的试写材料。用它来解释脚本怎么取标题很合适。要是说我们因为这十四篇笔记才做了 Reader Zero，就把项目的来历编出来了。

## 想借鉴一篇喜欢的产品发布帖？

把链接和这段话一起交给助手。

```text
$reader-zero 读这篇发布帖，再顺着链接看演示和 README。作者原来要自己做哪一步？
回到我的项目，看看读者做完第一个例子，能不能亲眼看到开头说的变化。
```

假设一款阅读器主打离线阅读。演示到联网打开文章就结束了，你信吗？先存一篇，断网后再打开它，顺手点一篇没存过的，区别就看得见了。

## 只有一个对话窗口，也能独立试读吗？

可以请助手另开一个不带当前对话记录的子会话。在 [Codex CLI](https://developers.openai.com/codex/subagents/) 里用 `/subagents` 打开子会话，或查看 [Claude Code 的子会话记录](https://code.claude.com/docs/en/sub-agents)，核对读者收到了什么、怎么回答。无法确认读者事先看过哪些材料时，就换个读者。

同一个助手分饰两角，报告应标明**自查**。也可以把允许分享的 README 单独交给同事或一个新对话。按顺序问完[这两个问题](skills/reader-zero/references/reader-test.md)，再把原话带回给助手。

## 已经有写 README 的技能了，还用得上吗？

[better-readme](https://github.com/tommy0103/better-readme-skill) 会检查从介绍用途到动手试用的顺序。[PerfectREADME](https://github.com/huazilab/PerfectREADME) 会从一份新下载的代码开始，走通首次使用。想知道新人第一眼看懂了什么，或换个输入后还会不会做，可以用 Reader Zero。

## 设计哲学

[这个示例脚本](examples/first-line/README.md)把笔记的第一条非空行当成标题。换作你，会删掉下面两句话吗？

> 我想让每篇笔记都有标题。后来有一阵子，我有十四篇笔记都叫星期二。

**这个玩笑值得留。** 习惯把日期写在标题前面的人，读到「星期二」就知道要出什么事了。三位 AI 读者各看一稿，最想留下的都是这两句。

**只改容易误解的地方。** 城市数据集的试写稿多用了 353 字节，给了读者一个能自己筛选的例子。复测时，新读者能指着两条记录解释为什么不能直接数行。

**整篇把人带错了方向，再重写。** 作者为什么选这条路，读者要付出什么代价，写在他做决定的地方。想换个角度试写，可以用 `$reader-zero 参考 GitHub Trending 重写首页`。

[这页早期版本的中英文盲测记录](evidence/blind.md) · [查看八个开源项目和一个合成示例的 31 份 AI 试读记录](evidence/README.md)，或直接比较[原稿](examples/first-line/README.md)、[第一稿](examples/first-line/before.md)、[第二稿](examples/first-line/after.md)和[复测稿](examples/first-line/follow-up.md)。八个项目的第二轮优化稿的总字节数增加了 1.3%。这些历史试读无法说明真人偏好。

[MIT 许可证](LICENSE)
