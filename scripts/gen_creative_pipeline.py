#!/usr/bin/env python3
"""Generate creative-pipeline.excalidraw for the GitHub profile README."""

from __future__ import annotations

import json
import random
import string
import time
from pathlib import Path

random.seed(21)
NOW = int(time.time() * 1000)
INDEX = 0


def nid() -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=12))


def next_index() -> str:
    global INDEX
    INDEX += 1
    return f"a{INDEX}"


def base(**kw):
    el = {
        "id": nid(),
        "x": 0,
        "y": 0,
        "width": 0,
        "height": 0,
        "angle": 0,
        "strokeColor": "#1e293b",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "index": next_index(),
        "roundness": None,
        "seed": random.randint(1, 2**31 - 1),
        "version": 1,
        "versionNonce": random.randint(1, 2**31 - 1),
        "isDeleted": False,
        "boundElements": None,
        "updated": NOW,
        "link": None,
        "locked": False,
    }
    el.update(kw)
    return el


def rect(x, y, w, h, bg, stroke, dashed=False, link=None):
    return base(
        type="rectangle",
        x=x,
        y=y,
        width=w,
        height=h,
        backgroundColor=bg,
        strokeColor=stroke,
        strokeStyle="dashed" if dashed else "solid",
        roundness={"type": 3},
        link=link,
        boundElements=[],
    )


def text(x, y, w, h, content, size=18, color="#0f172a", align="center", valign="middle", container=None, family=1):
    return base(
        type="text",
        x=x,
        y=y,
        width=w,
        height=h,
        text=content,
        originalText=content,
        fontSize=size,
        fontFamily=family,
        textAlign=align,
        verticalAlign=valign,
        baseline=size,
        lineHeight=1.25,
        containerId=container,
        strokeColor=color,
        backgroundColor="transparent",
        roundness=None,
        autoResize=True,
    )


def bind_text(box, txt):
    txt["containerId"] = box["id"]
    box["boundElements"] = (box.get("boundElements") or []) + [{"id": txt["id"], "type": "text"}]
    txt["x"] = box["x"] + 8
    txt["y"] = box["y"] + 8
    txt["width"] = box["width"] - 16
    txt["height"] = box["height"] - 16


def arrow(x1, y1, x2, y2, start=None, end=None, color="#334155"):
    el = base(
        type="arrow",
        x=x1,
        y=y1,
        width=x2 - x1,
        height=y2 - y1,
        strokeColor=color,
        backgroundColor="transparent",
        fillStyle="solid",
        strokeWidth=2,
        roundness={"type": 2},
        points=[[0, 0], [x2 - x1, y2 - y1]],
        lastCommittedPoint=None,
        startBinding=None,
        endBinding=None,
        startArrowhead=None,
        endArrowhead="arrow",
        elbowed=False,
    )
    if start:
        el["startBinding"] = {"elementId": start["id"], "focus": 0, "gap": 6}
        start["boundElements"] = (start.get("boundElements") or []) + [{"id": el["id"], "type": "arrow"}]
    if end:
        el["endBinding"] = {"elementId": end["id"], "focus": 0, "gap": 6}
        end["boundElements"] = (end.get("boundElements") or []) + [{"id": el["id"], "type": "arrow"}]
    return el


def labeled(box, content, size=16, color="#0f172a"):
    t = text(0, 0, 10, 10, content, size=size, color=color)
    bind_text(box, t)
    return t


SVG = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 620" width="1120" height="620" role="img" aria-labelledby="title desc">
  <title id="title">Match-3 Ad Creative Pipeline</title>
  <desc id="desc">片头与玩法汇合成片。设计源文件和参考视频进入 Melo，浏览器渲染是主路径；成片不够时才导出 JSON 到 AE/Blender，ae-blender-skill 把元素回流。音效由 nanoAuralRuntime 混入成片。</desc>
  <defs>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#2563eb"/>
    </marker>
    <marker id="arrow-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#ca8a04"/>
    </marker>
    <marker id="arrow-slate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#64748b"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#7c3aed"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="1120" height="620" fill="#ffffff"/>

  <text x="560" y="36" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="26" font-weight="700" fill="#0f172a">Match-3 Ad Creative Pipeline</text>
  <text x="560" y="60" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="15" fill="#64748b">素材结构 · 片头 Hook + 主体玩法 Gameplay</text>

  <rect x="40" y="80" width="270" height="64" rx="12" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
  <text x="175" y="106" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="15" font-weight="700" fill="#334155">设计源文件</text>
  <text x="175" y="128" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#64748b">动画与材质</text>

  <rect x="350" y="80" width="290" height="64" rx="12" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
  <text x="495" y="106" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="15" font-weight="700" fill="#334155">参考视频</text>
  <text x="495" y="128" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#64748b">建成可编辑工程</text>

  <line x1="175" y1="144" x2="175" y2="174" stroke="#64748b" stroke-width="2" marker-end="url(#arrow-slate)"/>
  <line x1="495" y1="144" x2="495" y2="174" stroke="#64748b" stroke-width="2" marker-end="url(#arrow-slate)"/>

  <a href="https://dongyuan21.github.io/melo-game-creative-studio/" target="_blank">
    <rect x="40" y="176" width="640" height="168" rx="16" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
    <text x="360" y="210" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="15" font-weight="700" fill="#1e3a8a">melo-game-creative-studio</text>
    <text x="360" y="234" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="14" fill="#1d4ed8">浏览器渲染 · 主路径</text>
    <text x="360" y="266" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="14" fill="#1e3a8a">复用动画与材质，或按参考视频建工程</text>
    <text x="360" y="290" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="14" fill="#1e3a8a">Chromium 逐帧渲染 → 导出视频</text>
    <text x="360" y="314" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="14" fill="#1e3a8a">CLI for agents</text>
  </a>

  <rect x="820" y="176" width="260" height="168" rx="16" fill="#fffbeb" stroke="#ca8a04" stroke-width="2" stroke-dasharray="7 5"/>
  <text x="950" y="208" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="14" font-weight="700" fill="#854d0e">仅当浏览器成片不够</text>
  <text x="950" y="240" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#92400e">导出 JSON</text>
  <text x="950" y="262" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#92400e">Agent → AE / Blender</text>
  <a href="https://github.com/dongyuan21/ae-blender-skill" target="_blank">
    <text x="950" y="292" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700" fill="#166534">ae-blender-skill</text>
  </a>
  <text x="950" y="314" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#166534">拆出可复用元素</text>

  <line x1="680" y1="230" x2="818" y2="230" stroke="#ca8a04" stroke-width="2" marker-end="url(#arrow-gold)"/>
  <line x1="820" y1="312" x2="682" y2="312" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="750" y="300" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="12" fill="#2563eb">assets 回流</text>

  <rect x="40" y="388" width="250" height="78" rx="12" fill="#f8fafc" stroke="#64748b" stroke-width="2" stroke-dasharray="7 5"/>
  <text x="165" y="420" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="15" font-weight="700" fill="#334155">Hook / 片头</text>
  <text x="165" y="444" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#64748b">C 端批量 · 不在本仓库</text>

  <line x1="290" y1="427" x2="348" y2="427" stroke="#64748b" stroke-width="2" marker-end="url(#arrow-slate)"/>
  <line x1="520" y1="344" x2="520" y2="386" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="430" y="374" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="12" fill="#1d4ed8">玩法正片</text>

  <rect x="350" y="388" width="340" height="78" rx="12" fill="#ecfeff" stroke="#0e7490" stroke-width="2"/>
  <text x="520" y="420" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="15" font-weight="700" fill="#155e75">成片</text>
  <text x="520" y="444" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#0f766e">片头 + 玩法正片</text>

  <a href="https://github.com/dongyuan21/nanoAuralRuntime" target="_blank">
    <rect x="350" y="500" width="340" height="72" rx="14" fill="#f3e8ff" stroke="#7c3aed" stroke-width="2"/>
    <text x="520" y="530" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700" fill="#5b21b6">nanoAuralRuntime</text>
    <text x="520" y="552" text-anchor="middle" font-family="ui-sans-serif, system-ui, sans-serif" font-size="13" fill="#6b21a8">Foley / SFX 混入成片</text>
  </a>
  <line x1="520" y1="466" x2="520" y2="498" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow-purple)"/>
</svg>
"""


def main():
    elements = []

    title = text(40, 16, 1040, 36, "Match-3 Ad Creative Pipeline", size=28, color="#0f172a", align="center")
    subtitle = text(
        40,
        64,
        1000,
        28,
        "素材结构  ·  片头 Hook  +  主体玩法 Gameplay",
        size=18,
        color="#475569",
        align="center",
    )
    elements += [title, subtitle]

    source = rect(40, 80, 270, 64, "#f8fafc", "#64748b")
    source_t = labeled(source, "设计源文件\n动画与材质", size=16, color="#334155")
    reference = rect(350, 80, 290, 64, "#f8fafc", "#64748b")
    reference_t = labeled(reference, "参考视频\n建成可编辑工程", size=16, color="#334155")
    elements += [source, source_t, reference, reference_t]
    elements.append(arrow(175, 144, 175, 176, start=source, color="#64748b"))
    elements.append(arrow(495, 144, 495, 176, start=reference, color="#64748b"))

    melo = rect(
        40,
        176,
        640,
        168,
        "#dbeafe",
        "#2563eb",
        link="https://dongyuan21.github.io/melo-game-creative-studio/",
    )
    melo_t = labeled(
        melo,
        "melo-game-creative-studio\n浏览器渲染 · 主路径\n复用动画与材质，或按参考视频建工程\nChromium 逐帧渲染 → 导出视频\nCLI for agents",
        size=15,
        color="#1e3a8a",
    )
    side = rect(820, 176, 260, 168, "#fffbeb", "#ca8a04", dashed=True)
    side_t = labeled(
        side,
        "仅当浏览器成片不够\n导出 JSON\nAgent → AE / Blender\nae-blender-skill\n拆出可复用元素",
        size=15,
        color="#854d0e",
    )
    elements += [melo, melo_t, side, side_t]
    elements.append(arrow(680, 230, 820, 230, start=melo, end=side, color="#ca8a04"))
    elements.append(arrow(820, 312, 680, 312, start=side, end=melo, color="#2563eb"))
    elements.append(text(680, 286, 140, 20, "assets 回流", size=13, color="#2563eb", align="center"))

    hook = rect(40, 388, 250, 78, "#f8fafc", "#64748b", dashed=True)
    hook_t = labeled(hook, "Hook / 片头\nC 端批量 · 不在本仓库", size=15, color="#334155")
    cut = rect(350, 388, 340, 78, "#ecfeff", "#0e7490")
    cut_t = labeled(cut, "成片\n片头 + 玩法正片", size=16, color="#155e75")
    elements += [hook, hook_t, cut, cut_t]
    elements.append(arrow(290, 427, 350, 427, start=hook, end=cut, color="#64748b"))
    elements.append(arrow(520, 344, 520, 388, start=melo, end=cut, color="#2563eb"))
    elements.append(text(400, 352, 80, 20, "玩法正片", size=13, color="#1d4ed8", align="center"))

    audio = rect(
        350,
        500,
        340,
        72,
        "#f3e8ff",
        "#7c3aed",
        link="https://github.com/dongyuan21/nanoAuralRuntime",
    )
    audio_t = labeled(audio, "nanoAuralRuntime\nFoley / SFX 混入成片", size=15, color="#5b21b6")
    elements += [audio, audio_t]
    elements.append(arrow(520, 466, 520, 500, start=cut, end=audio, color="#7c3aed"))

    doc = {
        "type": "excalidraw",
        "version": 2,
        "source": "https://excalidraw.com",
        "elements": elements,
        "appState": {
            "gridSize": None,
            "viewBackgroundColor": "#ffffff",
        },
        "files": {},
    }
    root = Path(__file__).resolve().parents[1]
    out = root / "creative-pipeline.excalidraw"
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {out} ({len(elements)} elements)")

    svg_path = root / "creative-pipeline.svg"
    svg_path.write_text(SVG, encoding="utf-8")
    print(f"wrote {svg_path}")

    try:
        import cairosvg
    except ImportError:
        print("skip png: install cairosvg to regenerate creative-pipeline.png")
        return

    # Cairo/Pango cannot resolve GitHub's ui-* stacks; remap to local CJK fonts.
    png_svg = (
        SVG.replace(
            'font-family="ui-sans-serif, system-ui, sans-serif"',
            'font-family="Noto Sans CJK SC, Noto Sans CJK JP, sans-serif"',
        ).replace(
            'font-family="ui-monospace, SFMono-Regular, Menlo, monospace"',
            'font-family="Noto Sans CJK SC, Noto Sans Mono CJK SC, monospace"',
        )
    )
    png_path = root / "creative-pipeline.png"
    cairosvg.svg2png(
        bytestring=png_svg.encode("utf-8"),
        write_to=str(png_path),
        output_width=2240,
        output_height=1240,
    )
    print(f"wrote {png_path}")


if __name__ == "__main__":
    main()
