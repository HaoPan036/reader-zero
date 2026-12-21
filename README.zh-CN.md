# Reader Zero · 零号读者

[English](README.md) · [试一次](#试一次) · [试读记录](evidence/README.md) · [技能原文](skills/reader-zero/SKILL.md)

**读者做对了，哪一步是 README 教的，哪一步是他本来就会的？**

Reader Zero 是给 **Codex 和 Claude Code** 用的 README 编辑技能。独立试读时，另一位助手或真人只看 README 和一道换了输入的题，写下自己会怎么做、预计看到什么。你的编程助手再照着这些步骤实测，找出差异。

[一次 ripgrep 试读](evidence/README.md)里，两位 AI 读者都找齐了包含 `v2.0` 的三个文件。一份稿子教了读者用 `-F` 按原文搜索。另一位读者本来就知道写成 `v2\.0` 才能避开 `v2X0`。**命令跑通了，说明里缺的那句话反而更难发现了。**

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

在这个项目里新开会话。Codex 输入 `$reader-zero`，Claude Code 输入 `/reader-zero`，在同一条消息里接上这段话。

```text
做一次独立读者测试。只给新读者看 README 和一道换了输入的题。
让他先写出步骤和预期结果，再由你对照项目验证。
找出第一处需要读者自己猜的地方，给出最小改法。先别改文件。
```

只想快速审阅，也可以直接问「第一次来的人可能卡在哪一步？先别改文件」。[技能说明](skills/reader-zero/SKILL.md)用中文写成，中英文都能提问。可选的取样脚本需要 Python 3。

## 只有一个对话窗口，算独立试读吗？

可以在一个窗口里发起。看报告有没有写明**另一个读者只拿到了文稿和题目**，再看他的预测、实测结果和他自己补上的步骤。让已经读过源码的助手扮演新手，只能算自查。

如果报告标明**自查**，可以把允许分享的 README 和题目交给同事，或放进一个没有项目背景的新对话，再把答案带回原会话验证。[试读方法](skills/reader-zero/references/reader-test.md)

## 已经有写 README 的技能了，还用得上吗？

[better-readme](https://github.com/tommy0103/better-readme-skill) 会检查从介绍用途到动手试用的顺序。[PerfectREADME](https://github.com/huazilab/PerfectREADME) 会从一份新下载的代码开始，走通首次使用。示例已经跑通，想知道新人换个输入还能不能做对，就用 Reader Zero。

## 设计哲学

**有些话，一字不改最好。** [这个虚构的脚本](examples/first-line/README.md)把笔记的第一条非空行当成标题。作者多说了两句。

> 我想让每篇笔记都有标题。后来有一阵子，我有十四篇笔记都叫星期二。

习惯把日期写在标题前面的人，读到「星期二」就知道要出什么事了。三位 AI 读者各看一稿，最想留下的都是这个玩笑。

**知道哪一句会误导，就改那一处。** 有位读者看完开头，记住了「一座城市一行」。补进一个能亲手筛选的例子后，另一位读者能解释为什么直接数行会把柏林的 Köpenick 算两遍。这次修改多用了 353 字节。

**整篇把人带错了方向，再重写。** 作者为什么选这条路，读者要付出什么代价，写在他做决定的地方。想换个角度试写，可以用 `$reader-zero 参考 GitHub Trending 重写首页`。

[查看八个开源项目和一个合成示例的 31 份 AI 试读记录](evidence/README.md)，或直接比较[原稿](examples/first-line/README.md)、[第一稿](examples/first-line/before.md)、[第二稿](examples/first-line/after.md)和[复测稿](examples/first-line/follow-up.md)。八个项目的第二轮优化稿合计长了 1.3%。这些历史试读无法说明真人偏好。

[MIT 许可证](LICENSE)
