<p align="center">
  <a href="https://github.com/dongyuan21">English</a> · <strong>简体中文</strong>
</p>

<h1 align="center">你好 👋，我是东远</h1>
<h3 align="center">用户增长工程师 | AI Agent 开发者 | 奥林匹克举重爱好者</h3>

<p align="center">
  <a href="https://dongyuan21.github.io/melo-game-creative-studio/" target="_blank">
    <img src="https://img.shields.io/badge/Melo_Studio-live-orange?logo=githubpages&logoColor=white" alt="Melo 在线工作台">
  </a>
  <a href="https://github.com/dongyuan21/melo-game-creative-studio" target="_blank">
    <img src="https://img.shields.io/badge/Melo-source-181717?logo=github&logoColor=white" alt="Melo 源码">
  </a>
  <a href="https://github.com/dongyuan21/nanoAuralRuntime" target="_blank">
    <img src="https://img.shields.io/badge/nanoAuralRuntime-audio-blue?logo=audiomack&logoColor=white" alt="nanoAuralRuntime 音频系统">
  </a>
</p>

---

### 🔭 正在做的事

- **休闲游戏素材**：[Melo](https://dongyuan21.github.io/melo-game-creative-studio/)（[源码](https://github.com/dongyuan21/melo-game-creative-studio)）是下面这条链路里的三消工作台和 CLI。Agent 从设计源文件复用动画和材质，或按参考视频做成可编辑工程。一次批量里，2 小时导出 72 条视频，50 条通过内审并投放，单条模型调用费低于 1 美元。论文：[arXiv:2612.17416](https://arxiv.org/abs/2612.17416)
- **广告投放**：云端 Agent 在 Meta 和 TikTok 上做素材测试，自动投放，回收效果，并在日报里解释异常。
- **简历**：[英文页](https://dongyuan21.github.io/resume/) · [English PDF](https://github.com/dongyuan21/dongyuan21/blob/main/resume-en.pdf) · [中文 PDF](https://github.com/dongyuan21/dongyuan21/blob/main/resume-zh.pdf)

### 📄 技术报告

**面向消除类游戏广告素材的可复用生产系统**  
*系统设计、实现与生产实践*  
Dongyuan Li、Yuwei Liu · 2026

**[arXiv:2612.17416](https://arxiv.org/abs/2612.17416)** · **[中文阅读版](https://github.com/dongyuan21/dongyuan21/blob/main/papers/melo-gcs-technical-report-zh.pdf)** · **[English reading edition](https://github.com/dongyuan21/dongyuan21/blob/main/papers/melo-gcs-technical-report-en.pdf)**

2026 年 9 月 20 日发表于 arXiv（cs.HC）。仓库里的 PDF 是同一篇稿件的插图阅读版：图是按正文重绘的解释性示意图，未收录原始案例截图，说明见 PDF 首页。

### 🎬 广告素材生产流程

一条投放素材由 **片头钩子 + 玩法正片** 组成。

**片头**在面向用户的流程里批量制作，不在这个仓库里。**玩法正片**在 [melo-game-creative-studio](https://dongyuan21.github.io/melo-game-creative-studio/) 里完成。Agent 从设计源文件进入，复用动画和材质，或把参考视频做成可编辑工程。Chromium 逐帧渲染并导出视频。

浏览器成片不够时，Melo 导出 JSON，Agent 转成 After Effects 或 Blender 工程。[ae-blender-skill](https://github.com/dongyuan21/ae-blender-skill) 把这些源文件拆成可复用元素，再送回 Melo。

片头和玩法正片汇合成片。[nanoAuralRuntime](https://github.com/dongyuan21/nanoAuralRuntime) 把 Foley 和音效混进去。

<p align="center">
  <img src="./creative-pipeline.png" alt="广告素材生产流程：片头与玩法正片、Melo、专业软件 Skill 和 nanoAuralRuntime" />
</p>

<p align="center">
  <a href="./creative-pipeline.excalidraw">查看 Excalidraw 图源</a>
</p>

### 💪 代码之外

- **奥林匹克举重**：抓举 **70 kg**｜挺举 **90 kg**｜高翻 **100 kg**。
- **篮球**：享受球场内外的团队协作 🏀。
- **个人理念**：*“在 AI 时代，审美判断与价值观尤为重要。”*

### 🌱 正在探索

- **从三消扩展到更多玩法**：扩展 Melo 的棋盘与玩法表达，复用已有渲染和导出流程。
- **创意与投放反馈闭环**：将消耗和 ROI 信号反馈到棋盘生成与镜头选择中。
