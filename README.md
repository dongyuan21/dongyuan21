<!-- 
  Hi! I'm Dongyuan Li — an internet engineer with 5+ years in user growth, 
  casual games, ad creatives, and AI-native applications. Also lifting heavy things.
-->

<p align="center">
  <strong>English</strong> · <a href="https://github.com/dongyuan21/dongyuan21/blob/main/README.zh-CN.md">简体中文</a>
</p>

<h1 align="center">Hi 👋, I'm Dongyuan</h1>
<h3 align="center">User Growth Engineer | AI Agent Builder | Olympic Weightlifter</h3>

<p align="center">
  <a href="https://dongyuan21.github.io/melo-game-creative-studio/" target="_blank">
    <img src="https://img.shields.io/badge/Melo_Studio-live-orange?logo=githubpages&logoColor=white" alt="Melo Studio live">
  </a>
  <a href="https://github.com/dongyuan21/melo-game-creative-studio" target="_blank">
    <img src="https://img.shields.io/badge/Melo-source-181717?logo=github&logoColor=white" alt="Melo source">
  </a>
  <a href="https://github.com/dongyuan21/nanoAuralRuntime" target="_blank">
    <img src="https://img.shields.io/badge/nanoAuralRuntime-audio-blue?logo=audiomack&logoColor=white" alt="nanoAuralRuntime">
  </a>
</p>

---

### 🔭 What I'm Working On
- **Casual puzzle creatives**: [Melo](https://dongyuan21.github.io/melo-game-creative-studio/) ([source](https://github.com/dongyuan21/melo-game-creative-studio)) is the match-3 studio and CLI in the pipeline below. An agent reuses animation and materials from design source files, or turns a reference video into an editable project. In one batch, 72 videos were exported in 2 hours; 50 passed internal review and were launched. Model-call cost per video was under $1. Paper: [arXiv:2612.17416](https://arxiv.org/abs/2612.17416)
- **Paid UA**: A cloud agent tests creatives on Meta and TikTok, launches ads, collects performance, and explains anomalies in the daily report
- **Resume**: [English CV](https://dongyuan21.github.io/resume/) · [PDF](https://github.com/dongyuan21/dongyuan21/blob/main/resume-en.pdf) · [中文 PDF](https://github.com/dongyuan21/dongyuan21/blob/main/resume-zh.pdf)

### 📄 Technical Report

**A Reusable Production System for Casual Puzzle Game Ad Creatives**  
*Design, Implementation, and Production Practice*  
Dongyuan Li, Yuwei Liu · 2026

**[arXiv:2612.17416](https://arxiv.org/abs/2612.17416)** · **[English reading edition](https://github.com/dongyuan21/dongyuan21/blob/main/papers/melo-gcs-technical-report-en.pdf)** · **[中文阅读版](https://github.com/dongyuan21/dongyuan21/blob/main/papers/melo-gcs-technical-report-zh.pdf)**

Published on arXiv on 20 September 2026 (cs.HC). The PDFs in this repository are illustrated reading editions of that manuscript. Figures are explanatory redraws, and original case screenshots are not reproduced. Edition notes are included in both PDFs.

### 🎬 Ad Creative Pipeline

A UA creative is **hook + gameplay**.

The **hook** is batch-made in a C-end workflow and is not in this GitHub. The **gameplay body** is built in [melo-game-creative-studio](https://dongyuan21.github.io/melo-game-creative-studio/). Agents enter from design source files, reusing animation and materials, or from a reference video that becomes an editable project. Chromium renders the frames and exports the video.

When the browser picture is not enough, Melo exports JSON. An agent turns it into an After Effects or Blender project. [ae-blender-skill](https://github.com/dongyuan21/ae-blender-skill) breaks those sources into reusable elements and sends them back.

The hook and the gameplay body meet in the finished cut. [nanoAuralRuntime](https://github.com/dongyuan21/nanoAuralRuntime) mixes Foley and SFX into it.

<p align="center">
  <img src="./creative-pipeline.png" alt="Match-3 ad creative pipeline: hook + gameplay, Melo, ae-blender-skill, nanoAuralRuntime" />
</p>

<p align="center">
  <a href="./creative-pipeline.excalidraw">Open the Excalidraw source</a>
</p>

### 💪 Strength Beyond Code
- **Olympic Weightlifting**: Snatch **70kg** | Clean & Jerk **90kg** | Power Clean **100kg**
- **Basketball**: Team player on and off the court 🏀
- **Philosophy**: *"In the age of AI, aesthetic judgment and values matter most."*

### 🌱 Currently Exploring
- **Beyond Match-3**: Extending Melo's board grammar to more casual genres without rewriting the render / export loop  
- **Creative Closed Loop**: Feeding spend / ROI signals back into board generation and shot selection  
