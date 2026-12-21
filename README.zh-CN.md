# Reader Zero · 零号读者

[English](README.md) · [试一次](#试一次) · [试读记录](evidence/README.md) · [技能原文](skills/reader-zero/SKILL.md)

**命令跑通了，说明里缺的那句话反而更难发现了。**

Reader Zero 是给 **Codex 和 Claude Code** 用的 README 编辑技能。你可以指定一份新输入，也可以让助手挑。独立试读时，新读者（另一位助手或真人）只看 README 和题目，写下步骤和预期结果。你的编程助手再用项目副本验证。

[一次 ripgrep 试读](evidence/README.md)里，两位 AI 读者都找齐了包含 `v2.0` 的三个文件。一份稿子教了读者用 `-F` 按原文搜索。读另一份稿子的人本来就知道用 `v2\.0` 避开 `v2X0`。两条命令都跑通了。

差别要多问一句才看得出来。**「哪句话告诉你要这样做？哪一步是你本来就会的？」**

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
$reader-zero 做一次独立读者测试。只给新读者看 README 和一道换了输入的题。
请他写下步骤、预期结果和原文依据。把题目和回答给我看。
在临时副本里验证安全的步骤，标明哪些结果没法核实。
有问题就给出最小改法，别改我的项目。
```

只想快速审阅，可以用 `$reader-zero 第一次来的人会卡在哪一步？给出改法，先别改文件。` [技能说明](skills/reader-zero/SKILL.md)用中文写成，中英文都能提问。只有可选的取样脚本需要 Python 3。

## 只有一个对话窗口，也能独立试读吗？

可以请助手另开一个不带当前对话记录的子会话。在 [Codex CLI](https://developers.openai.com/codex/subagents/) 里用 `/subagents` 打开子会话，或查看 [Claude Code 的子会话记录](https://code.claude.com/docs/en/sub-agents)，核对读者收到了什么、怎么回答。无法确认读者事先看过哪些材料时，就换个读者。

同一个助手分饰两角，报告应标明**自查**。想拿到独立答案，可以把允许分享的 README 和题目交给同事，或放进一个没有项目背景的新对话，再把预测带回原会话，与实测结果对照。[试读方法](skills/reader-zero/references/reader-test.md)

## 已经有写 README 的技能了，还用得上吗？

[better-readme](https://github.com/tommy0103/better-readme-skill) 会检查从介绍用途到动手试用的顺序。[PerfectREADME](https://github.com/huazilab/PerfectREADME) 会从一份新下载的代码开始，走通首次使用。示例已经跑通，想知道新人换个输入还能不能做对，就用 Reader Zero。

## 设计哲学

[这个示例脚本](examples/first-line/README.md)把笔记的第一条非空行当成标题。换作你，会删掉下面两句话吗？

> 我想让每篇笔记都有标题。后来有一阵子，我有十四篇笔记都叫星期二。

**这个玩笑值得留。** 习惯把日期写在标题前面的人，读到「星期二」就知道要出什么事了。三位 AI 读者各看一稿，最想留下的都是这两句。

**知道哪一句会误导，就改那一处。** 有位读者看完开头，记住了「一座城市一行」。补进一个能亲手筛选的例子后，另一位读者能解释为什么直接数行会把柏林的 Köpenick 算两遍。这次修改多用了 353 字节。

**整篇把人带错了方向，再重写。** 作者为什么选这条路，读者要付出什么代价，写在他做决定的地方。想换个角度试写，可以用 `$reader-zero 参考 GitHub Trending 重写首页`。

[查看八个开源项目和一个合成示例的 31 份 AI 试读记录](evidence/README.md)，或直接比较[原稿](examples/first-line/README.md)、[第一稿](examples/first-line/before.md)、[第二稿](examples/first-line/after.md)和[复测稿](examples/first-line/follow-up.md)。八个项目的第二轮优化稿的总字节数增加了 1.3%。这些历史试读无法说明真人偏好。

[MIT 许可证](LICENSE)
