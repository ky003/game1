import base64
import os
import zipfile

base_dir = "/working_dir/c_1f4419f2850ebd2e"
webp_dir = os.path.join(base_dir, "artifacts/file_generation/ttl=63d/intermediate/ai_chan_webp")
png_dir = os.path.join(base_dir, "artifacts/file_generation/ttl=63d/output/ai_chan_assets")
out_dir = os.path.join(base_dir, "artifacts/file_generation/ttl=63d/output")
os.makedirs(out_dir, exist_ok=True)

def load_b64(name):
    with open(os.path.join(webp_dir, f"{name}.webp"), "rb") as f:
        return "data:image/webp;base64," + base64.b64encode(f.read()).decode("ascii")

sprites_js = (
    "const SPRITE_DATA = {\n"
    f'  gpt: "{load_b64("gpt")}",\n'
    f'  claude: "{load_b64("claude")}",\n'
    f'  deepseek: "{load_b64("deepseek")}",\n'
    f'  gemini: "{load_b64("gemini")}"\n'
    "};"
)

html_template = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#fdf2f8">
<title>AI娘连线茶话会 ✨</title>
<style>
  :root {
    --bg1: #fff6fa;
    --bg2: #eef4ff;
    --bg3: #ecfdf5;
    --ink: #27223a;
    --muted: #6c6482;
    --glass: rgba(255, 255, 255, 0.78);
    --glass-strong: rgba(255, 255, 255, 0.92);
    --border: rgba(255, 255, 255, 0.85);
    --shadow: 0 14px 36px rgba(55, 41, 92, 0.14);
    --accent: #10a37f;
    --accent-soft: #d1fae5;
    --accent-2: #6366f1;
    --radius: 24px;
    --safe-top: env(safe-area-inset-top, 0px);
    --safe-bot: env(safe-area-inset-bottom, 0px);
  }

  * {
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
    user-select: none;
    -webkit-user-select: none;
  }

  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    height: 100dvh;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", system-ui, sans-serif;
    color: var(--ink);
    background:
      radial-gradient(circle at 15% 15%, var(--bg1) 0%, transparent 45%),
      radial-gradient(circle at 85% 20%, var(--bg2) 0%, transparent 48%),
      radial-gradient(circle at 50% 90%, var(--bg3) 0%, transparent 55%),
      linear-gradient(155deg, #fff5f8 0%, #f1f5ff 52%, #edfbf6 100%);
    touch-action: none;
  }

  /* Ambient floating sparkles on PC/background */
  .bg-canvas {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  }

  .app {
    position: relative;
    z-index: 1;
    width: 100%;
    height: 100%;
    height: 100dvh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: max(8px, var(--safe-top)) 8px max(10px, var(--safe-bot));
  }

  .shell {
    position: relative;
    width: 100%;
    max-width: 440px;
    height: 100%;
    max-height: 860px;
    display: flex;
    flex-direction: column;
    background: rgba(255, 255, 255, 0.56);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 2px solid var(--border);
    border-radius: 30px;
    box-shadow: var(--shadow), inset 0 1px 0 rgba(255,255,255,0.9);
    overflow: hidden;
  }

  @media (max-width: 480px) {
    .app { padding: 0; }
    .shell {
      max-width: 100%;
      max-height: 100%;
      border-radius: 0;
      border: none;
      box-shadow: none;
    }
  }

  /* HUD Header */
  .hud {
    flex: 0 0 auto;
    padding: max(10px, var(--safe-top)) 12px 8px;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .hud-stat {
    flex: 1;
    background: var(--glass);
    border: 1.5px solid rgba(255,255,255,0.9);
    border-radius: 16px;
    padding: 6px 10px;
    box-shadow: 0 4px 12px rgba(45,35,80,0.06);
    min-width: 0;
  }
  .hud-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.06em;
    color: var(--muted);
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .hud-val {
    font-size: 20px;
    font-weight: 900;
    font-variant-numeric: tabular-nums;
    line-height: 1.15;
    color: var(--ink);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .timer-wrap {
    position: relative;
    width: 58px;
    height: 58px;
    flex: 0 0 58px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--glass-strong);
    border-radius: 50%;
    box-shadow: 0 6px 16px rgba(45,35,80,0.1);
  }
  .timer-wrap svg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    transform: rotate(-90deg);
  }
  .timer-text {
    font-size: 19px;
    font-weight: 900;
    font-variant-numeric: tabular-nums;
    color: var(--ink);
    position: relative;
    z-index: 1;
  }
  .timer-wrap.warn .timer-text { color: #ef4444; animation: pulseWarn 0.55s ease-in-out infinite alternate; }
  @keyframes pulseWarn { from { transform: scale(1); } to { transform: scale(1.16); } }

  .hud-btns {
    display: flex;
    gap: 6px;
    flex: 0 0 auto;
  }
  .icon-btn {
    width: 36px;
    height: 36px;
    border-radius: 12px;
    border: 1.5px solid rgba(255,255,255,0.9);
    background: var(--glass);
    color: var(--ink);
    font-size: 16px;
    display: grid;
    place-items: center;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(45,35,80,0.06);
    transition: transform 0.12s ease, background 0.15s ease;
  }
  .icon-btn:active { transform: scale(0.9); }

  /* Fever bar */
  .fever-row {
    flex: 0 0 auto;
    padding: 0 14px 6px;
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .fever-pill {
    font-size: 10px;
    font-weight: 900;
    letter-spacing: 0.08em;
    padding: 2px 7px;
    border-radius: 999px;
    background: rgba(39,34,58,0.08);
    color: var(--muted);
    flex: 0 0 auto;
    transition: all 0.25s ease;
  }
  .fever-pill.active {
    background: linear-gradient(90deg, #ff5f9e, #ffb347, #5eead4, #60a5fa, #a78bfa);
    background-size: 220% 100%;
    animation: rainbowShift 1.6s linear infinite;
    color: #fff;
    box-shadow: 0 0 14px rgba(167,139,250,0.65);
  }
  @keyframes rainbowShift { from { background-position: 0% 50%; } to { background-position: 220% 50%; } }

  .bar-track {
    flex: 1;
    height: 10px;
    border-radius: 999px;
    background: rgba(39, 34, 58, 0.08);
    overflow: hidden;
    position: relative;
    box-shadow: inset 0 1px 3px rgba(0,0,0,0.08);
  }
  .bar-fill {
    height: 100%;
    width: 0%;
    border-radius: 999px;
    background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6);
    transition: width 0.14s ease-out;
  }
  .bar-fill.fever-on {
    background: linear-gradient(90deg, #fb7185, #fbbf24, #34d399, #60a5fa, #c084fc);
    background-size: 200% 100%;
    animation: rainbowShift 1.1s linear infinite;
  }

  .combo-chip {
    font-size: 11px;
    font-weight: 900;
    color: #db2777;
    min-width: 58px;
    text-align: right;
    font-variant-numeric: tabular-nums;
  }

  /* Board */
  .board-wrap {
    flex: 1 1 auto;
    position: relative;
    margin: 0 10px;
    border-radius: 24px;
    background:
      radial-gradient(circle at 50% 0%, rgba(255,255,255,0.85) 0%, rgba(255,255,255,0.35) 100%),
      linear-gradient(180deg, rgba(255,255,255,0.45) 0%, rgba(235,240,255,0.52) 100%);
    border: 2px solid rgba(255,255,255,0.92);
    box-shadow: inset 0 6px 20px rgba(70,55,120,0.08), 0 8px 20px rgba(55,40,95,0.06);
    overflow: hidden;
    min-height: 240px;
  }
  .board-wrap.fever-glow {
    box-shadow: inset 0 0 28px rgba(244,114,182,0.35), 0 0 22px rgba(139,92,246,0.32);
    border-color: rgba(255,255,255,1);
  }
  #gameCanvas {
    display: block;
    width: 100%;
    height: 100%;
    touch-action: none;
    cursor: pointer;
  }

  /* Skill cut-in banner */
  .cutin {
    position: absolute;
    left: 0;
    right: 0;
    top: 26%;
    transform: translateX(-115%);
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 18px;
    background: linear-gradient(90deg, rgba(39,34,58,0.92), rgba(75,55,125,0.86));
    color: #fff;
    box-shadow: 0 12px 30px rgba(0,0,0,0.28);
    pointer-events: none;
    z-index: 12;
    opacity: 0;
  }
  .cutin.show {
    animation: cutinSlide 1.15s cubic-bezier(.2,.9,.2,1) forwards;
  }
  @keyframes cutinSlide {
    0%   { transform: translateX(-110%); opacity: 0; }
    16%  { transform: translateX(0%); opacity: 1; }
    78%  { transform: translateX(0%); opacity: 1; }
    100% { transform: translateX(115%); opacity: 0; }
  }
  .cutin img {
    width: 58px;
    height: 58px;
    border-radius: 50%;
    background: rgba(255,255,255,0.92);
    border: 2.5px solid #fff;
    object-fit: contain;
    flex: 0 0 58px;
  }
  .cutin-title {
    font-size: 16px;
    font-weight: 900;
    letter-spacing: 0.04em;
  }
  .cutin-sub {
    font-size: 12px;
    opacity: 0.92;
    margin-top: 2px;
  }

  /* Bottom Controls */
  .dock {
    flex: 0 0 auto;
    padding: 10px 12px max(12px, var(--safe-bot));
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .skill-btn {
    flex: 1;
    height: 58px;
    border-radius: 20px;
    border: 2px solid rgba(255,255,255,0.95);
    background: var(--glass);
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 12px 6px 6px;
    cursor: pointer;
    box-shadow: 0 8px 18px rgba(45,35,80,0.1);
    position: relative;
    overflow: hidden;
    transition: transform 0.12s ease, box-shadow 0.2s ease;
  }
  .skill-btn:active { transform: scale(0.96); }
  .skill-btn .skill-fill {
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 0%;
    background: linear-gradient(90deg, var(--accent), var(--accent-2));
    opacity: 0.22;
    transition: width 0.18s ease-out;
    pointer-events: none;
  }
  .skill-btn.ready {
    background: linear-gradient(125deg, var(--accent), var(--accent-2));
    color: #fff;
    box-shadow: 0 8px 24px rgba(99,102,241,0.42);
    animation: readyBounce 0.9s ease-in-out infinite alternate;
  }
  .skill-btn.ready .skill-fill { opacity: 0; }
  .skill-btn.ready .skill-sub { color: rgba(255,255,255,0.92); }
  @keyframes readyBounce { from { transform: scale(1); } to { transform: scale(1.03); } }

  .skill-avatar {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: #fff;
    border: 2px solid rgba(255,255,255,0.95);
    object-fit: contain;
    position: relative;
    z-index: 1;
    flex: 0 0 44px;
  }
  .skill-meta {
    position: relative;
    z-index: 1;
    text-align: left;
    min-width: 0;
    flex: 1;
  }
  .skill-name {
    font-size: 14px;
    font-weight: 900;
    line-height: 1.15;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .skill-sub {
    font-size: 11px;
    font-weight: 600;
    color: var(--muted);
    margin-top: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .shuffle-btn {
    flex: 0 0 68px;
    height: 58px;
    border-radius: 20px;
    border: 2px solid rgba(255,255,255,0.95);
    background: var(--glass);
    color: var(--ink);
    font-size: 11px;
    font-weight: 800;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 2px;
    cursor: pointer;
    box-shadow: 0 8px 18px rgba(45,35,80,0.08);
    transition: transform 0.12s ease;
  }
  .shuffle-btn span:first-child { font-size: 20px; line-height: 1; }
  .shuffle-btn:active { transform: scale(0.92); }
  .shuffle-btn.spinning span:first-child { animation: spinOnce 0.55s cubic-bezier(.3,1.3,.5,1); }
  @keyframes spinOnce { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }

  /* Overlay Screens (Start / Pause / GameOver) */
  .overlay {
    position: absolute;
    inset: 0;
    z-index: 20;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 20px 16px;
    background: rgba(252, 248, 255, 0.88);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    overflow-y: auto;
    transition: opacity 0.25s ease;
  }
  .overlay.hidden {
    opacity: 0;
    pointer-events: none;
  }

  .hero-badge {
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: var(--accent-2);
    background: rgba(99,102,241,0.1);
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 6px;
  }
  .title {
    font-size: 28px;
    font-weight: 900;
    margin: 0;
    letter-spacing: 0.02em;
    background: linear-gradient(120deg, #10a37f, #4d6bfe, #9b72cb, #d97757);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    text-align: center;
  }
  .subtitle {
    font-size: 12.5px;
    color: var(--muted);
    margin: 6px 0 14px;
    text-align: center;
    line-height: 1.45;
  }

  /* Mode Switch */
  .mode-switch {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 5px;
    width: 100%;
    max-width: 360px;
    background: rgba(39,34,58,0.06);
    padding: 5px;
    border-radius: 14px;
    margin-bottom: 6px;
  }
  .mode-btn {
    border: none;
    background: transparent;
    border-radius: 10px;
    padding: 6px 9px;
    font-size: 12px;
    font-weight: 800;
    color: var(--muted);
    cursor: pointer;
    transition: all 0.16s ease;
    white-space: nowrap;
  }
  .mode-btn.active {
    background: #fff;
    color: var(--ink);
    box-shadow: 0 3px 10px rgba(45,35,80,0.12);
  }
  .mode-hint {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--muted);
    min-height: 17px;
    margin-bottom: 9px;
    text-align: center;
  }
  /* Quest Bar */
  .quest-bar {
    display: none;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin: 2px 10px 6px;
    padding: 5px 10px;
    border-radius: 12px;
    background: rgba(255,255,255,0.82);
    border: 1.5px solid rgba(168,85,247,0.22);
    box-shadow: 0 3px 10px rgba(45,35,80,0.06);
    font-size: 12px;
    font-weight: 800;
    color: var(--ink);
  }
  .quest-bar.show { display: flex; }
  .quest-left { display: flex; align-items: center; gap: 6px; }
  .quest-left img { width: 22px; height: 22px; border-radius: 50%; background: #f8fafc; }
  .quest-lv {
    padding: 2px 7px;
    border-radius: 99px;
    background: rgba(168,85,247,0.14);
    color: #7c3aed;
    font-size: 11px;
  }
  .quest-prog { font-variant-numeric: tabular-nums; color: #7c3aed; }

  /* Character Picker Grid */
  .picker-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    width: 100%;
    max-width: 360px;
    margin-bottom: 14px;
  }
  .char-card {
    position: relative;
    background: rgba(255,255,255,0.88);
    border: 2.5px solid rgba(255,255,255,0.95);
    border-radius: 18px;
    padding: 10px 8px 9px;
    text-align: center;
    cursor: pointer;
    box-shadow: 0 6px 16px rgba(45,35,80,0.07);
    transition: transform 0.14s ease, border-color 0.16s ease, box-shadow 0.16s ease;
  }
  .char-card:active { transform: scale(0.96); }
  .char-card.selected {
    transform: translateY(-2px);
    box-shadow: 0 10px 22px rgba(45,35,80,0.13);
  }
  .char-card img {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: #f8fafc;
    object-fit: contain;
    margin: 0 auto 4px;
    display: block;
    transition: transform 0.18s ease;
  }
  .char-card.selected img { transform: scale(1.08); }
  .char-name {
    font-size: 13.5px;
    font-weight: 900;
    line-height: 1.2;
  }
  .char-skill {
    font-size: 10.5px;
    font-weight: 700;
    margin-top: 2px;
    padding: 2px 6px;
    border-radius: 999px;
    display: inline-block;
  }
  .char-desc {
    font-size: 10px;
    color: var(--muted);
    margin-top: 3px;
    line-height: 1.3;
  }

  .cta-btn {
    width: 100%;
    max-width: 310px;
    padding: 14px 20px;
    border: none;
    border-radius: 18px;
    font-size: 17px;
    font-weight: 900;
    letter-spacing: 0.05em;
    color: #fff;
    background: linear-gradient(120deg, var(--accent), var(--accent-2));
    box-shadow: 0 10px 26px rgba(99,102,241,0.36);
    cursor: pointer;
    transition: transform 0.12s ease, box-shadow 0.15s ease;
  }
  .cta-btn:active { transform: scale(0.96); }

  .ghost-btn {
    width: 100%;
    max-width: 310px;
    margin-top: 8px;
    padding: 11px 18px;
    border: 1.5px solid rgba(39,34,58,0.12);
    border-radius: 16px;
    font-size: 14px;
    font-weight: 800;
    color: var(--ink);
    background: rgba(255,255,255,0.8);
    cursor: pointer;
  }
  .ghost-btn:active { transform: scale(0.97); }

  .tiny-tip {
    margin-top: 10px;
    font-size: 11px;
    color: var(--muted);
    text-align: center;
    line-height: 1.5;
  }
  .pc-only { display: none; }
  @media (hover: hover) and (pointer: fine) {
    .pc-only { display: inline; }
  }

  /* Result card */
  .rank-badge {
    width: 78px;
    height: 78px;
    border-radius: 26px;
    display: grid;
    place-items: center;
    font-size: 36px;
    font-weight: 900;
    color: #fff;
    background: linear-gradient(135deg, #f59e0b, #ec4899, #8b5cf6);
    box-shadow: 0 12px 28px rgba(236,72,153,0.35);
    margin-bottom: 10px;
    transform: rotate(-6deg);
  }
  .result-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    width: 100%;
    max-width: 330px;
    margin: 12px 0 14px;
  }
  .r-box {
    background: rgba(255,255,255,0.9);
    border-radius: 14px;
    padding: 8px 6px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(45,35,80,0.06);
  }
  .r-num {
    font-size: 18px;
    font-weight: 900;
    font-variant-numeric: tabular-nums;
  }
  .r-lbl {
    font-size: 10px;
    color: var(--muted);
    font-weight: 700;
    margin-top: 2px;
  }
  .new-best {
    display: inline-block;
    font-size: 11px;
    font-weight: 900;
    color: #fff;
    background: linear-gradient(90deg, #f43f5e, #f59e0b);
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 6px;
  }
</style>
</head>
<body>
<canvas class="bg-canvas" id="bgCanvas"></canvas>

<div class="app">
  <div class="shell" id="shell">
    <!-- HUD -->
    <div class="hud">
      <div class="hud-stat">
        <div class="hud-label"><span>SCORE</span><span id="bestLabel">BEST 0</span></div>
        <div class="hud-val" id="scoreVal">0</div>
      </div>

      <div class="timer-wrap" id="timerWrap">
        <svg viewBox="0 0 60 60">
          <circle cx="30" cy="30" r="25" fill="none" stroke="rgba(39,34,58,0.09)" stroke-width="5"/>
          <circle id="timerArc" cx="30" cy="30" r="25" fill="none" stroke="url(#timerGrad)" stroke-width="5" stroke-linecap="round" stroke-dasharray="157.08" stroke-dashoffset="0"/>
          <defs>
            <linearGradient id="timerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#10a37f"/>
              <stop offset="50%" stop-color="#4d6bfe"/>
              <stop offset="100%" stop-color="#c084fc"/>
            </linearGradient>
          </defs>
        </svg>
        <div class="timer-text" id="timerVal">60</div>
      </div>

      <div class="hud-btns">
        <button class="icon-btn" id="muteBtn" title="音效开关 (M)">🔊</button>
        <button class="icon-btn" id="pauseBtn" title="暂停 (Esc)">⏸</button>
      </div>
    </div>

    <!-- Fever Bar -->
    <div class="fever-row">
      <div class="fever-pill" id="feverPill">FEVER</div>
      <div class="bar-track"><div class="bar-fill" id="feverFill"></div></div>
      <div class="combo-chip" id="comboChip"></div>
    </div>

    <!-- Quest Bar (only shown in Quest mode) -->
    <div class="quest-bar" id="questBar">
      <div class="quest-left">
        <span class="quest-lv" id="questLv">Lv.1</span>
        <img id="questIcon" alt="目标">
        <span id="questText">目标：消除 8 枚</span>
      </div>
      <div class="quest-prog" id="questProg">0 / 8</div>
    </div>

    <!-- Playfield -->
    <div class="board-wrap" id="boardWrap">
      <canvas id="gameCanvas"></canvas>
      <div class="cutin" id="cutin">
        <img id="cutinImg" alt="AI娘">
        <div>
          <div class="cutin-title" id="cutinTitle">技能发动！</div>
          <div class="cutin-sub" id="cutinSub">交给我吧！</div>
        </div>
      </div>
    </div>

    <!-- Bottom Dock -->
    <div class="dock">
      <button class="skill-btn" id="skillBtn">
        <div class="skill-fill" id="skillFill"></div>
        <img class="skill-avatar" id="skillAvatar" alt="伙伴">
        <div class="skill-meta">
          <div class="skill-name" id="skillName">万物生成</div>
          <div class="skill-sub" id="skillSub">充能 0%</div>
        </div>
      </button>
      <button class="shuffle-btn" id="shuffleBtn" title="摇匀泡泡 (R)">
        <span>🌀</span>
        <span>摇一摇</span>
      </button>
    </div>

    <!-- Start Overlay -->
    <div class="overlay" id="startOverlay">
      <div class="hero-badge">GPT · Claude · DeepSeek · Gemini</div>
      <h1 class="title">AI娘连线茶话会</h1>
      <p class="subtitle">滑动连接 <b>3个以上</b> 同款AI娘即可消除！<br>一次连 <b>6个以上</b> 会诞生 ✨ <b>彩虹万能Token</b></p>

      <div class="mode-switch">
        <button class="mode-btn active" data-mode="arcade">⏱ 60秒挑战</button>
        <button class="mode-btn" data-mode="rush">⚡ 极速三色</button>
        <button class="mode-btn" data-mode="moves">🎯 步数挑战</button>
        <button class="mode-btn" data-mode="quest">👑 委托任务</button>
        <button class="mode-btn" data-mode="zen">☕ 摸鱼无尽</button>
      </div>
      <div class="mode-hint" id="modeHint">经典60秒冲刺，FEVER +3秒</div>

      <div class="picker-grid" id="pickerGrid"></div>

      <button class="cta-btn" id="startBtn">开始茶话会 ✨</button>
      <div class="tiny-tip">
        手机端单手拖拽即可畅玩<span class="pc-only"> ｜ PC端：空格释放大招 · R 摇匀 · M 静音</span>
      </div>
    </div>

    <!-- Pause Overlay -->
    <div class="overlay hidden" id="pauseOverlay">
      <h2 class="title" style="font-size:24px;margin-bottom:6px;">☕ 稍微歇口气</h2>
      <p class="subtitle">茶杯里的AI娘正在等你回来～</p>
      <button class="cta-btn" id="resumeBtn">继续游戏</button>
      <button class="ghost-btn" id="restartFromPauseBtn">重新开始</button>
      <button class="ghost-btn" id="backTitleBtn">更换AI娘 / 模式</button>
    </div>

    <!-- Game Over Overlay -->
    <div class="overlay hidden" id="resultOverlay">
      <div class="new-best hidden" id="newBestTag">🎉 刷新最高分！</div>
      <div class="rank-badge" id="rankBadge">S</div>
      <h2 class="title" style="font-size:24px;" id="resultTitle">茶话会结束！</h2>
      <p class="subtitle" id="resultQuote" style="margin-bottom:4px;"></p>

      <div class="result-grid">
        <div class="r-box"><div class="r-num" id="resScore">0</div><div class="r-lbl">本局得分</div></div>
        <div class="r-box"><div class="r-num" id="resBest">0</div><div class="r-lbl">历史最高</div></div>
        <div class="r-box"><div class="r-num" id="resMaxChain">0</div><div class="r-lbl">最长连线</div></div>
        <div class="r-box"><div class="r-num" id="resPopped">0</div><div class="r-lbl">消除总数</div></div>
        <div class="r-box"><div class="r-num" id="resMaxCombo">0</div><div class="r-lbl">最高连击</div></div>
        <div class="r-box"><div class="r-num" id="resSkills">0</div><div class="r-lbl">技能次数</div></div>
      </div>

      <button class="cta-btn" id="playAgainBtn">再来一局 ✨</button>
      <button class="ghost-btn" id="resultHomeBtn">更换AI娘 / 模式</button>
    </div>
  </div>
</div>

<script>
(() => {
  /*SPRITE_PLACEHOLDER*/

  const AI_LIST = [
    {
      id: "gpt",
      name: "GPT娘",
      color: "#10A37F",
      light: "#D1FAE5",
      dark: "#0B6E55",
      ring: "#34D399",
      accent2: "#0EA5E9",
      skillName: "万物生成",
      skillDesc: "同化随机10枚泡泡",
      quote: "交给我吧，马上为你生成好！",
      endQuote: "今天的灵感也很充沛呢，下次继续！"
    },
    {
      id: "claude",
      name: "Claude娘",
      color: "#D97757",
      light: "#FFEDD5",
      dark: "#9A4328",
      ring: "#FB923C",
      accent2: "#E11D48",
      skillName: "长文整理",
      skillDesc: "优雅清除中央大片",
      quote: "让我把这些思路整理整齐～",
      endQuote: "节奏非常优雅，像读完一本好书。"
    },
    {
      id: "deepseek",
      name: "DeepSeek娘",
      color: "#4D6BFE",
      light: "#DBEAFE",
      dark: "#263BB5",
      ring: "#38BDF8",
      accent2: "#06B6D4",
      skillName: "深度推理",
      skillDesc: "全消数量最多角色",
      quote: "思考完毕，最优解就是——全消！",
      endQuote: "算力拉满，这一局推理得漂亮！"
    },
    {
      id: "gemini",
      name: "Gemini娘",
      color: "#8B5CF6",
      light: "#EDE9FE",
      dark: "#5B21B6",
      ring: "#C084FC",
      accent2: "#3B82F6",
      skillName: "多模态双星",
      skillDesc: "十字爆破+彩虹Token",
      quote: "双子星光束，全模态闪耀！",
      endQuote: "闪闪发光的表现，给你点赞！"
    }
  ];

  const AI_MAP = Object.fromEntries(AI_LIST.map(a => [a.id, a]));
  const IMAGES = {};
  for (const a of AI_LIST) {
    const img = new Image();
    img.src = SPRITE_DATA[a.id];
    IMAGES[a.id] = img;
  }

  /* ================= Audio Engine (Web Audio Synth) ================= */
  class SoundFX {
    constructor() {
      this.ctx = null;
      this.muted = localStorage.getItem("ai_pop_muted") === "1";
    }
    unlock() {
      if (this.muted) return;
      if (!this.ctx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (AC) this.ctx = new AC();
      }
      if (this.ctx && this.ctx.state === "suspended") this.ctx.resume().catch(() => {});
    }
    toggle() {
      this.muted = !this.muted;
      localStorage.setItem("ai_pop_muted", this.muted ? "1" : "0");
      if (!this.muted) { this.unlock(); this.chime(660, 0.08, 0.08); }
      return this.muted;
    }
    chime(freq, dur = 0.09, gain = 0.08, type = "sine") {
      if (this.muted || !this.ctx) return;
      const now = this.ctx.currentTime;
      const o = this.ctx.createOscillator();
      const g = this.ctx.createGain();
      o.type = type;
      o.frequency.setValueAtTime(freq, now);
      g.gain.setValueAtTime(0.0001, now);
      g.gain.exponentialRampToValueAtTime(gain, now + 0.012);
      g.gain.exponentialRampToValueAtTime(0.0001, now + dur);
      o.connect(g);
      g.connect(this.ctx.destination);
      o.start(now);
      o.stop(now + dur + 0.02);
    }
    link(step) {
      const pent = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.66, 1318.51, 1567.98];
      const f = pent[Math.min(step, pent.length - 1)] * (step >= pent.length ? 1.06 : 1);
      this.chime(f, 0.11, 0.085, "triangle");
    }
    pop(count) {
      if (this.muted || !this.ctx) return;
      const base = 340 + Math.min(count, 10) * 32;
      this.chime(base, 0.12, 0.09, "sine");
      setTimeout(() => this.chime(base * 1.48, 0.14, 0.075, "triangle"), 38);
      if (count >= 6) {
        setTimeout(() => this.chime(base * 2.0, 0.22, 0.09, "sine"), 80);
      }
    }
    bomb() {
      if (this.muted || !this.ctx) return;
      const now = this.ctx.currentTime;
      const o = this.ctx.createOscillator();
      const g = this.ctx.createGain();
      o.type = "triangle";
      o.frequency.setValueAtTime(220, now);
      o.frequency.exponentialRampToValueAtTime(55, now + 0.28);
      g.gain.setValueAtTime(0.16, now);
      g.gain.exponentialRampToValueAtTime(0.0001, now + 0.3);
      o.connect(g); g.connect(this.ctx.destination);
      o.start(now); o.stop(now + 0.32);
      this.chime(880, 0.2, 0.07, "sine");
    }
    fever() {
      if (this.muted || !this.ctx) return;
      [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => {
        setTimeout(() => this.chime(f, 0.24, 0.085, "triangle"), i * 60);
      });
    }
    skill() {
      if (this.muted || !this.ctx) return;
      [587.33, 739.99, 880, 1174.66, 1479.98].forEach((f, i) => {
        setTimeout(() => this.chime(f, 0.22, 0.09, "sine"), i * 48);
      });
    }
    shuffle() {
      if (this.muted || !this.ctx) return;
      [420, 520, 640].forEach((f, i) => {
        setTimeout(() => this.chime(f, 0.08, 0.06, "triangle"), i * 45);
      });
    }
    finish() {
      if (this.muted || !this.ctx) return;
      [523.25, 659.25, 783.99, 1046.5, 1318.5].forEach((f, i) => {
        setTimeout(() => this.chime(f, 0.32, 0.08, "triangle"), i * 85);
      });
    }
  }
  const sfx = new SoundFX();

  /* ================= Ambient Background Canvas ================= */
  const bgCanvas = document.getElementById("bgCanvas");
  const bgCtx = bgCanvas.getContext("2d");
  let bgW = 0, bgH = 0;
  const bgDots = Array.from({ length: 28 }, () => ({
    x: Math.random(),
    y: Math.random(),
    r: 1.5 + Math.random() * 4.5,
    vx: (Math.random() - 0.5) * 0.008,
    vy: -0.008 - Math.random() * 0.014,
    phase: Math.random() * Math.PI * 2,
    hue: [162, 18, 228, 272][Math.floor(Math.random() * 4)]
  }));
  function resizeBg() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    bgW = window.innerWidth; bgH = window.innerHeight;
    bgCanvas.width = bgW * dpr; bgCanvas.height = bgH * dpr;
    bgCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resizeBg();
  window.addEventListener("resize", resizeBg);
  function drawBg(dt, t) {
    bgCtx.clearRect(0, 0, bgW, bgH);
    for (const d of bgDots) {
      d.x += d.vx * dt;
      d.y += d.vy * dt;
      if (d.y < -0.05) { d.y = 1.05; d.x = Math.random(); }
      if (d.x < -0.05) d.x = 1.05;
      if (d.x > 1.05) d.x = -0.05;
      const alpha = 0.18 + 0.18 * Math.sin(t * 2 + d.phase);
      bgCtx.fillStyle = `hsla(${d.hue}, 82%, 70%, ${alpha})`;
      bgCtx.beginPath();
      bgCtx.arc(d.x * bgW, d.y * bgH, d.r, 0, Math.PI * 2);
      bgCtx.fill();
    }
  }

  /* ================= DOM Refs ================= */
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");
  const boardWrap = document.getElementById("boardWrap");
  const scoreVal = document.getElementById("scoreVal");
  const bestLabel = document.getElementById("bestLabel");
  const timerWrap = document.getElementById("timerWrap");
  const timerVal = document.getElementById("timerVal");
  const timerArc = document.getElementById("timerArc");
  const feverPill = document.getElementById("feverPill");
  const feverFill = document.getElementById("feverFill");
  const comboChip = document.getElementById("comboChip");
  const skillBtn = document.getElementById("skillBtn");
  const skillFill = document.getElementById("skillFill");
  const skillAvatar = document.getElementById("skillAvatar");
  const skillName = document.getElementById("skillName");
  const skillSub = document.getElementById("skillSub");
  const shuffleBtn = document.getElementById("shuffleBtn");
  const muteBtn = document.getElementById("muteBtn");
  const pauseBtn = document.getElementById("pauseBtn");
  const startOverlay = document.getElementById("startOverlay");
  const pauseOverlay = document.getElementById("pauseOverlay");
  const resultOverlay = document.getElementById("resultOverlay");
  const pickerGrid = document.getElementById("pickerGrid");
  const cutin = document.getElementById("cutin");
  const cutinImg = document.getElementById("cutinImg");
  const cutinTitle = document.getElementById("cutinTitle");
  const cutinSub = document.getElementById("cutinSub");
  const modeHint = document.getElementById("modeHint");
  const questBar = document.getElementById("questBar");
  const questLv = document.getElementById("questLv");
  const questIcon = document.getElementById("questIcon");
  const questText = document.getElementById("questText");
  const questProg = document.getElementById("questProg");

  const MODE_META = {
    arcade: { name: "60秒挑战", hint: "经典60秒冲刺，FEVER +3秒", time: 60 },
    rush:   { name: "极速三色", hint: "仅出现3位AI娘！45秒超爽长链连击", time: 45 },
    moves:  { name: "步数挑战", hint: "不限时共20步，大招与彩虹Token不耗步数", moves: 20 },
    quest:  { name: "委托任务", hint: "完成角色消除委托，奖励 +8秒 与额外加分", time: 55 },
    zen:    { name: "摸鱼无尽", hint: "无时间无步数限制，轻松解压连线" }
  };

  /* ================= Game State ================= */
  let state = "menu"; // menu | playing | paused | over
  let mode = localStorage.getItem("ai_pop_mode") || "arcade";
  if (!MODE_META[mode]) mode = "arcade";
  let partnerId = localStorage.getItem("ai_pop_partner") || "gemini";
  if (!AI_MAP[partnerId]) partnerId = "gemini";

  let W = 380, H = 520, dpr = 1;
  let bubbleR = 28;
  let targetCount = 42;
  const GAME_TIME = 60;
  const CIRCUM = 2 * Math.PI * 25;
  let modeTimeLimit = 60;
  let movesLeft = 20;
  let activeTypes = AI_LIST.map(a => a.id);
  let questLevel = 1;
  let questTargetType = "gemini";
  let questNeed = 8;
  let questDone = 0;

  let balls = [];
  let particles = [];
  let shockwaves = [];
  let floaters = [];
  let beams = [];
  let chain = [];
  let dragging = false;
  let pointerPos = { x: 0, y: 0 };

  let nextId = 1;
  let score = 0;
  let timeLeft = GAME_TIME;
  let combo = 0;
  let comboTimer = 0;
  let fever = 0;
  let feverActive = false;
  let feverTimer = 0;
  let skillCharge = 0;
  let shakeTime = 0;
  let shakeAmp = 0;
  let shuffleCooldown = 0;
  let hitStop = 0;

  // Stats
  let maxChain = 0;
  let poppedTotal = 0;
  let maxCombo = 0;
  let skillsUsed = 0;

  function getBestKey(m) { return `ai_pop_best_${m}`; }
  function getBest(m) { return parseInt(localStorage.getItem(getBestKey(m)) || "0", 10) || 0; }
  function setBest(m, v) { localStorage.setItem(getBestKey(m), String(v)); }

  function applyTheme() {
    const p = AI_MAP[partnerId];
    document.documentElement.style.setProperty("--accent", p.color);
    document.documentElement.style.setProperty("--accent-soft", p.light);
    document.documentElement.style.setProperty("--accent-2", p.accent2);
    skillAvatar.src = SPRITE_DATA[p.id];
    skillName.textContent = p.skillName;
    bestLabel.textContent = `BEST ${getBest(mode).toLocaleString()}`;
    if (modeHint && MODE_META[mode]) modeHint.textContent = MODE_META[mode].hint;
    if (questBar) questBar.classList.toggle("show", mode === "quest" && state === "playing");
  }

  /* ================= Picker UI ================= */
  function buildPicker() {
    pickerGrid.innerHTML = "";
    for (const a of AI_LIST) {
      const card = document.createElement("button");
      card.type = "button";
      card.className = "char-card" + (a.id === partnerId ? " selected" : "");
      if (a.id === partnerId) {
        card.style.borderColor = a.color;
        card.style.background = `linear-gradient(180deg, #ffffff 0%, ${a.light} 100%)`;
      }
      card.innerHTML = `
        <img src="${SPRITE_DATA[a.id]}" alt="${a.name}">
        <div class="char-name" style="color:${a.dark}">${a.name}</div>
        <div class="char-skill" style="background:${a.light};color:${a.dark}">${a.skillName}</div>
        <div class="char-desc">${a.skillDesc}</div>
      `;
      card.addEventListener("click", () => {
        sfx.unlock();
        sfx.link(AI_LIST.indexOf(a) + 1);
        partnerId = a.id;
        localStorage.setItem("ai_pop_partner", partnerId);
        applyTheme();
        buildPicker();
      });
      pickerGrid.appendChild(card);
    }
  }

  document.querySelectorAll(".mode-btn").forEach(btn => {
    btn.classList.toggle("active", btn.dataset.mode === mode);
    btn.addEventListener("click", () => {
      sfx.unlock();
      sfx.chime(660, 0.06, 0.06);
      mode = btn.dataset.mode;
      localStorage.setItem("ai_pop_mode", mode);
      document.querySelectorAll(".mode-btn").forEach(b => b.classList.toggle("active", b === btn));
      applyTheme();
    });
  });

  muteBtn.textContent = sfx.muted ? "🔇" : "🔊";
  muteBtn.addEventListener("click", () => {
    const m = sfx.toggle();
    muteBtn.textContent = m ? "🔇" : "🔊";
  });

  /* ================= Sizing ================= */
  function resizeBoard() {
    const rect = boardWrap.getBoundingClientRect();
    W = Math.max(260, rect.width);
    H = Math.max(260, rect.height);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    // Responsive bubble radius so ~6.5 bubbles fit across width
    bubbleR = Math.max(22, Math.min(34, W / 12.6));
    const cols = Math.floor(W / (bubbleR * 2.02));
    const rows = Math.floor((H * 0.88) / (bubbleR * 1.92));
    targetCount = Math.max(30, Math.min(48, Math.round(cols * rows * 0.96)));
  }
  function syncBoardSize(force = false) {
    const rect = boardWrap.getBoundingClientRect();
    const nw = Math.max(260, rect.width);
    const nh = Math.max(260, rect.height);
    if (!force && Math.abs(nw - W) < 0.5 && Math.abs(nh - H) < 0.5) return;
    resizeBoard();
    for (const b of balls) {
      b.r = b.isBomb ? bubbleR * 0.96 : bubbleR;
      b.x = Math.max(b.r + 3, Math.min(W - b.r - 3, b.x));
      b.y = Math.min(H - b.r - 4, b.y);
    }
  }
  window.addEventListener("resize", () => syncBoardSize(true));
  if (typeof ResizeObserver !== "undefined") {
    new ResizeObserver(() => syncBoardSize(false)).observe(boardWrap);
  }

  /* ================= Spawning ================= */
  function randomType() {
    const pool = activeTypes && activeTypes.length ? activeTypes : AI_LIST.map(a => a.id);
    return pool[Math.floor(Math.random() * pool.length)];
  }
  function setupActiveTypes() {
    if (mode === "rush") {
      const others = AI_LIST.map(a => a.id).filter(id => id !== partnerId);
      others.sort(() => Math.random() - 0.5);
      activeTypes = [partnerId, others[0], others[1]];
    } else {
      activeTypes = AI_LIST.map(a => a.id);
    }
  }
  function rollQuest(newLevel = false) {
    if (newLevel) questLevel++;
    const pool = activeTypes.filter(id => id !== questTargetType);
    questTargetType = (pool.length ? pool : activeTypes)[Math.floor(Math.random() * (pool.length ? pool.length : activeTypes.length))];
    questNeed = Math.min(18, 7 + Math.floor((questLevel - 1) * 1.5));
    questDone = 0;
    const t = AI_MAP[questTargetType];
    questLv.textContent = `Lv.${questLevel}`;
    questIcon.src = SPRITE_DATA[t.id];
    questText.textContent = `消除 ${t.name}`;
    questProg.textContent = `0 / ${questNeed}`;
  }

  function spawnBall(opts = {}) {
    const r = opts.isBomb ? bubbleR * 0.96 : bubbleR;
    const x = opts.x ?? (r + 4 + Math.random() * (W - 2 * r - 8));
    const y = opts.y ?? (-r - Math.random() * 140);
    return {
      id: nextId++,
      type: opts.type || randomType(),
      isBomb: !!opts.isBomb,
      x, y,
      vx: opts.vx ?? (Math.random() - 0.5) * 60,
      vy: opts.vy ?? (40 + Math.random() * 60),
      r,
      scale: opts.isBomb ? 0.2 : 0.85,
      angle: (Math.random() - 0.5) * 0.08,
      vAngle: 0,
      pulse: Math.random() * Math.PI * 2,
      popAnim: 0,
      highlight: 0
    };
  }

  function refillBoard(initial = false) {
    let safety = 0;
    while (balls.length < targetCount && safety < 40) {
      safety++;
      const y = initial
        ? H * 0.08 + Math.random() * (H * 0.65)
        : -bubbleR - Math.random() * 130;
      balls.push(spawnBall({ y }));
    }
  }

  /* ================= Effects ================= */
  function addParticles(x, y, color, count = 10, big = false) {
    for (let i = 0; i < count; i++) {
      const ang = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.5;
      const spd = (big ? 160 : 95) + Math.random() * (big ? 240 : 140);
      particles.push({
        x, y,
        vx: Math.cos(ang) * spd,
        vy: Math.sin(ang) * spd - 40,
        r: (big ? 4.5 : 3) + Math.random() * 4.5,
        color,
        life: 0.45 + Math.random() * 0.3,
        maxLife: 0.75,
        star: Math.random() > 0.45
      });
    }
  }
  function addShockwave(x, y, color, maxR = 110) {
    shockwaves.push({ x, y, r: 10, maxR, color, life: 0.42, maxLife: 0.42 });
  }
  function addFloater(x, y, text, color = "#27223a", size = 18) {
    floaters.push({ x, y, text, color, size, vy: -75, life: 0.85, maxLife: 0.85 });
  }
  function triggerShake(amp, dur) {
    shakeAmp = Math.max(shakeAmp, amp);
    shakeTime = Math.max(shakeTime, dur);
  }
  function showCutin(ai, label) {
    cutinImg.src = SPRITE_DATA[ai.id];
    cutinTitle.textContent = `${ai.name} · ${ai.skillName}`;
    cutinSub.textContent = label || ai.quote;
    cutin.classList.remove("show");
    void cutin.offsetWidth;
    cutin.classList.add("show");
  }
  function vibrate(ms) {
    try { if (navigator.vibrate) navigator.vibrate(ms); } catch {}
  }

  /* ================= Scoring & Popping ================= */
  function popSet(list, opts = {}) {
    if (!list.length) return 0;
    const ids = new Set(list.map(b => b.id));
    const removed = [];
    balls = balls.filter(b => {
      if (ids.has(b.id)) { removed.push(b); return false; }
      return true;
    });
    if (!removed.length) return 0;

    // Combo update
    combo = comboTimer > 0 ? combo + 1 : 1;
    comboTimer = feverActive ? 4.4 : 3.2;
    if (combo > maxCombo) maxCombo = combo;

    const n = removed.length;
    poppedTotal += n;
    const chainMult = n >= 8 ? 2.4 : n >= 6 ? 1.8 : n >= 4 ? 1.3 : 1.0;
    const comboMult = 1 + Math.min(combo - 1, 15) * 0.12;
    const feverMult = feverActive ? 2.0 : 1.0;
    const skillMult = opts.skillMult || 1.0;
    const pts = Math.round(n * 100 * chainMult * comboMult * feverMult * skillMult);
    score += pts;

    // Average center for popup
    let cx = 0, cy = 0;
    for (const b of removed) {
      cx += b.x; cy += b.y;
      const col = b.isBomb ? "#a855f7" : AI_MAP[b.type].color;
      addParticles(b.x, b.y, col, n >= 6 ? 12 : 7, n >= 6);
    }
    cx /= n; cy /= n;

    addFloater(
      Math.max(46, Math.min(W - 46, cx)),
      Math.max(36, Math.min(H - 36, cy)),
      `+${pts.toLocaleString()}`,
      feverActive ? "#db2777" : opts.color || "#27223a",
      n >= 7 ? 24 : n >= 5 ? 21 : 18
    );

    if (n >= 6 && opts.spawnBomb !== false) {
      balls.push(spawnBall({ x: cx, y: cy, isBomb: true, vy: -90 }));
      addShockwave(cx, cy, "#a855f7", 105);
      addFloater(cx, Math.max(26, cy - 28), "✨ 彩虹Token!", "#7c3aed", 16);
    }

    if (n >= 5 || opts.big) {
      triggerShake(Math.min(10, 3 + n * 0.65), 0.22);
      hitStop = Math.max(hitStop, 0.032);
    }

    // Charge Fever
    if (!feverActive && !opts.noCharge) {
      fever = Math.min(100, fever + n * 4.6 + (combo >= 4 ? 5 : 0));
      if (fever >= 100) {
        feverActive = true;
        feverTimer = 10.0;
        fever = 100;
        sfx.fever();
        boardWrap.classList.add("fever-glow");
        feverPill.classList.add("active");
        if (mode === "arcade" || mode === "quest") {
          timeLeft = Math.min(modeTimeLimit + 25, timeLeft + 3);
          addFloater(W / 2, H * 0.28, "🔥 FEVER! +3秒", "#ec4899", 24);
        } else if (mode === "rush") {
          timeLeft = Math.min(modeTimeLimit + 20, timeLeft + 2);
          addFloater(W / 2, H * 0.28, "🔥 FEVER! +2秒", "#ec4899", 24);
        } else {
          addFloater(W / 2, H * 0.28, "🔥 FEVER! 得分×2", "#ec4899", 24);
        }
        triggerShake(7, 0.28);
      }
    }

    // Quest mode progress
    if (mode === "quest" && state === "playing") {
      const hitCount = removed.filter(b => !b.isBomb && b.type === questTargetType).length;
      if (hitCount > 0) {
        questDone += hitCount;
        if (questDone >= questNeed) {
          const bonusPts = 1200 + questLevel * 300;
          score += bonusPts;
          timeLeft = Math.min(modeTimeLimit + 30, timeLeft + 8);
          sfx.fever();
          triggerShake(6, 0.2);
          addFloater(W / 2, H * 0.34, `👑 委托完成! +8秒 +${bonusPts}`, "#7c3aed", 20);
          rollQuest(true);
        } else {
          questProg.textContent = `${questDone} / ${questNeed}`;
        }
      }
    }

    // Charge Skill
    if (!opts.isSkill) {
      skillCharge = Math.min(100, skillCharge + n * 6.2);
    }

    refillBoard(false);
    updateHUD();
    return pts;
  }

  function triggerBomb(bomb) {
    sfx.bomb();
    vibrate(25);
    const radius = bubbleR * 4.2;
    const targets = balls.filter(b => b.id === bomb.id || Math.hypot(b.x - bomb.x, b.y - bomb.y) <= radius);
    addShockwave(bomb.x, bomb.y, "#c084fc", radius);
    addShockwave(bomb.x, bomb.y, "#38bdf8", radius * 0.72);
    popSet(targets, { color: "#7c3aed", big: true, spawnBomb: false });
  }

  /* ================= Ultimate Skills ================= */
  function useSkill() {
    if (state !== "playing" || skillCharge < 100) return;
    const ai = AI_MAP[partnerId];
    skillCharge = 0;
    skillsUsed++;
    sfx.skill();
    vibrate([18, 25, 22]);
    showCutin(ai, ai.quote);
    triggerShake(8, 0.3);

    if (ai.id === "gpt") {
      // Convert up to 10 random non-gpt balls into gpt balls with sparkle glow
      const others = balls.filter(b => !b.isBomb && b.type !== "gpt");
      others.sort(() => Math.random() - 0.5);
      const chosen = others.slice(0, 10);
      chosen.forEach(b => {
        b.type = "gpt";
        b.scale = 1.32;
        b.highlight = 1.0;
        addParticles(b.x, b.y, ai.color, 7, false);
        addShockwave(b.x, b.y, ai.ring, bubbleR * 2.1);
      });
      if (chosen.length < 4) {
        // Also clear a few GPT balls if board is already full of GPT
        const gpts = balls.filter(b => b.type === "gpt").slice(0, 8);
        popSet(gpts, { isSkill: true, color: ai.color, skillMult: 1.35, big: true });
      }
      addFloater(W / 2, H * 0.42, "✨ 已生成同款！快连线！", ai.dark, 18);
    } else if (ai.id === "claude") {
      // Elegant central clearing wave
      const cx = W / 2, cy = H * 0.56;
      const rad = Math.min(W, H) * 0.42;
      addShockwave(cx, cy, ai.color, rad);
      addShockwave(cx, cy, "#fbbf24", rad * 0.72);
      const targets = balls.filter(b => Math.hypot(b.x - cx, b.y - cy) <= rad);
      popSet(targets, { isSkill: true, color: ai.dark, skillMult: 1.4, big: true, spawnBomb: false });
    } else if (ai.id === "deepseek") {
      // Clear the most abundant AI type across the entire board!
      const counts = {};
      for (const b of balls) {
        if (!b.isBomb) counts[b.type] = (counts[b.type] || 0) + 1;
      }
      let bestType = "deepseek", maxN = -1;
      for (const [k, v] of Object.entries(counts)) {
        if (v > maxN) { maxN = v; bestType = k; }
      }
      const targets = balls.filter(b => b.type === bestType);
      targets.forEach(b => addShockwave(b.x, b.y, AI_MAP[bestType].ring, bubbleR * 2.5));
      popSet(targets, { isSkill: true, color: ai.dark, skillMult: 1.55, big: true, spawnBomb: false });
      addFloater(W / 2, H * 0.4, `🎯 锁定 ${AI_MAP[bestType].name} ×${targets.length}`, ai.dark, 17);
    } else if (ai.id === "gemini") {
      // Cross starlight beams + spawn 1 Rainbow Token at center
      const cx = W / 2, cy = H * 0.55;
      beams.push({ x: cx, y: cy, horiz: true, life: 0.48, maxLife: 0.48 });
      beams.push({ x: cx, y: cy, horiz: false, life: 0.48, maxLife: 0.48 });
      const band = bubbleR * 1.95;
      const targets = balls.filter(b => Math.abs(b.y - cy) <= band || Math.abs(b.x - cx) <= band);
      popSet(targets, { isSkill: true, color: ai.dark, skillMult: 1.35, big: true, spawnBomb: false });
      balls.push(spawnBall({ x: cx, y: cy, isBomb: true, vy: -80 }));
      addShockwave(cx, cy, "#c084fc", 125);
    }
    updateHUD();
  }

  function shuffleBalls() {
    if (state !== "playing" || shuffleCooldown > 0) return;
    shuffleCooldown = 0.7;
    sfx.shuffle();
    vibrate(14);
    shuffleBtn.classList.remove("spinning");
    void shuffleBtn.offsetWidth;
    shuffleBtn.classList.add("spinning");
    for (const b of balls) {
      b.vy -= 260 + Math.random() * 240;
      b.vx += (Math.random() - 0.5) * 440;
      b.vAngle += (Math.random() - 0.5) * 2.4;
    }
    chain = [];
    dragging = false;
  }

  /* ================= Pointer Input ================= */
  function getPos(e) {
    const rect = canvas.getBoundingClientRect();
    return { x: e.clientX - rect.left, y: e.clientY - rect.top };
  }
  function findBallAt(x, y, pad = 1.18) {
    let best = null, bestD = Infinity;
    for (const b of balls) {
      const d = Math.hypot(b.x - x, b.y - y);
      if (d <= b.r * pad && d < bestD) {
        best = b; bestD = d;
      }
    }
    return best;
  }

  canvas.addEventListener("pointerdown", e => {
    if (state !== "playing") return;
    sfx.unlock();
    canvas.setPointerCapture(e.pointerId);
    const p = getPos(e);
    pointerPos = p;
    const hit = findBallAt(p.x, p.y, 1.24);
    if (!hit) return;
    if (hit.isBomb) {
      triggerBomb(hit);
      return;
    }
    dragging = true;
    chain = [hit];
    sfx.link(0);
    vibrate(8);
  });

  canvas.addEventListener("pointermove", e => {
    if (!dragging || state !== "playing") return;
    const p = getPos(e);
    pointerPos = p;
    const last = chain[chain.length - 1];
    if (!last) return;

    // Backtrack if dragging back onto second-to-last bubble
    if (chain.length >= 2) {
      const prev = chain[chain.length - 2];
      if (Math.hypot(p.x - prev.x, p.y - prev.y) <= prev.r * 1.15) {
        chain.pop();
        sfx.link(chain.length - 1);
        return;
      }
    }

    const hit = findBallAt(p.x, p.y, 1.22);
    if (!hit || hit.isBomb || hit.type !== last.type) return;
    if (chain.some(b => b.id === hit.id)) return;
    const dist = Math.hypot(hit.x - last.x, hit.y - last.y);
    if (dist <= bubbleR * 3.15) {
      chain.push(hit);
      hit.scale = 1.2;
      sfx.link(chain.length - 1);
      vibrate(8);
    }
  });

  function finishDrag() {
    if (!dragging) return;
    dragging = false;
    if (chain.length >= 3) {
      if (chain.length > maxChain) maxChain = chain.length;
      sfx.pop(chain.length);
      vibrate(chain.length >= 6 ? 24 : 14);
      popSet(chain.slice(), { color: AI_MAP[chain[0].type].dark });
      if (mode === "moves" && state === "playing") {
        movesLeft = Math.max(0, movesLeft - 1);
        updateHUD();
        if (movesLeft <= 0) {
          setTimeout(() => { if (state === "playing" && movesLeft <= 0) endGame(); }, 220);
        }
      }
    }
    chain = [];
  }
  canvas.addEventListener("pointerup", finishDrag);
  canvas.addEventListener("pointercancel", finishDrag);
  canvas.addEventListener("lostpointercapture", finishDrag);

  /* ================= Physics Step ================= */
  function stepPhysics(dt) {
    const gravity = 820;
    const subSteps = 2;
    const sdt = dt / subSteps;

    for (let s = 0; s < subSteps; s++) {
      for (const b of balls) {
        b.vy += gravity * sdt;
        b.vx *= Math.pow(0.92, sdt * 60);
        b.vy *= Math.pow(0.992, sdt * 60);
        b.x += b.vx * sdt;
        b.y += b.vy * sdt;
        b.vAngle = Math.max(-1.2, Math.min(1.2, b.vAngle));
        b.angle += b.vAngle * sdt;
        b.angle = Math.max(-0.24, Math.min(0.24, b.angle));
        b.vAngle *= Math.pow(0.84, sdt * 60);
        // Spring upright gently so chibi faces stay readable
        b.angle *= Math.pow(0.90, sdt * 60);

        if (b.x < b.r + 3) { b.x = b.r + 3; b.vx = Math.abs(b.vx) * 0.35; }
        if (b.x > W - b.r - 3) { b.x = W - b.r - 3; b.vx = -Math.abs(b.vx) * 0.35; }
        if (b.y > H - b.r - 4) {
          b.y = H - b.r - 4;
          if (Math.abs(b.vy) > 60) b.vy = -b.vy * 0.28;
          else b.vy = 0;
          b.vx *= 0.88;
        }
      }

      // Circle-circle resolution
      const n = balls.length;
      for (let i = 0; i < n; i++) {
        const a = balls[i];
        for (let j = i + 1; j < n; j++) {
          const b = balls[j];
          const dx = b.x - a.x;
          const dy = b.y - a.y;
          const minD = a.r + b.r + 1.2;
          const d2 = dx * dx + dy * dy;
          if (d2 >= minD * minD) continue;
          const d = Math.sqrt(d2) || 0.001;
          const nx = dx / d, ny = dy / d;
          const overlap = (minD - d) * 0.5;
          a.x -= nx * overlap; a.y -= ny * overlap;
          b.x += nx * overlap; b.y += ny * overlap;

          const rvx = b.vx - a.vx;
          const rvy = b.vy - a.vy;
          const vn = rvx * nx + rvy * ny;
          if (vn < 0) {
            const imp = -vn * 0.62;
            a.vx -= nx * imp; a.vy -= ny * imp;
            b.vx += nx * imp; b.vy += ny * imp;
            const tang = Math.max(-0.35, Math.min(0.35, (rvx * -ny + rvy * nx) * 0.0014));
            a.vAngle -= tang; b.vAngle += tang;
          }
        }
      }
    }

    for (const b of balls) {
      b.scale += (1 - b.scale) * Math.min(1, dt * 11);
      b.pulse += dt * 3.4;
      if (b.highlight > 0) b.highlight = Math.max(0, b.highlight - dt * 1.4);
    }
  }

  /* ================= Render ================= */
  function drawStar(cx, cy, outerR, innerR, points = 4) {
    ctx.beginPath();
    for (let i = 0; i < points * 2; i++) {
      const r = i % 2 === 0 ? outerR : innerR;
      const a = (Math.PI * i) / points - Math.PI / 2;
      const x = cx + Math.cos(a) * r;
      const y = cy + Math.sin(a) * r;
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.closePath();
  }

  function drawBall(b, isSelected) {
    const sc = b.scale * (isSelected ? 1.13 : 1);
    ctx.save();
    ctx.translate(b.x, b.y);
    ctx.scale(sc, sc);

    // Subtle ground/drop shadow
    ctx.fillStyle = "rgba(40,30,75,0.12)";
    ctx.beginPath();
    ctx.arc(0, 3.5, b.r * 0.96, 0, Math.PI * 2);
    ctx.fill();

    if (b.isBomb) {
      const g = ctx.createRadialGradient(-b.r * 0.25, -b.r * 0.3, 2, 0, 0, b.r);
      g.addColorStop(0, "#ffffff");
      g.addColorStop(0.35, "#f0abfc");
      g.addColorStop(0.7, "#818cf8");
      g.addColorStop(1, "#38bdf8");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(0, 0, b.r, 0, Math.PI * 2);
      ctx.fill();

      ctx.strokeStyle = "#fff";
      ctx.lineWidth = 3;
      ctx.stroke();

      ctx.rotate(b.pulse * 0.9);
      ctx.fillStyle = "#fff";
      drawStar(0, 0, b.r * 0.62, b.r * 0.24, 4);
      ctx.fill();

      ctx.restore();
      return;
    }

    const ai = AI_MAP[b.type];
    const img = IMAGES[b.type];

    // Bubble base circle
    const grad = ctx.createRadialGradient(-b.r * 0.28, -b.r * 0.32, 3, 0, 0, b.r);
    grad.addColorStop(0, "#ffffff");
    grad.addColorStop(0.72, ai.light);
    grad.addColorStop(1, ai.ring);
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(0, 0, b.r, 0, Math.PI * 2);
    ctx.fill();

    // Clip and draw chibi portrait
    ctx.save();
    ctx.beginPath();
    ctx.arc(0, 0, b.r - 2.4, 0, Math.PI * 2);
    ctx.clip();
    ctx.rotate(b.angle);
    if (img && img.complete && img.naturalWidth > 0) {
      const s = b.r * 1.98;
      ctx.drawImage(img, -s / 2, -s / 2 + b.r * 0.04, s, s);
    }
    ctx.restore();

    // Glossy rim highlight
    ctx.strokeStyle = isSelected ? "#fff" : ai.color;
    ctx.lineWidth = isSelected ? 4 : 2.6;
    ctx.beginPath();
    ctx.arc(0, 0, b.r - 1.2, 0, Math.PI * 2);
    ctx.stroke();

    if (isSelected || b.highlight > 0) {
      ctx.strokeStyle = isSelected ? ai.color : `rgba(255,255,255,${b.highlight})`;
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(0, 0, b.r + 3.2 + Math.sin(b.pulse * 2.5) * 1.4, 0, Math.PI * 2);
      ctx.stroke();
    }

    // Top specular shine
    ctx.fillStyle = "rgba(255,255,255,0.52)";
    ctx.beginPath();
    ctx.ellipse(-b.r * 0.34, -b.r * 0.42, b.r * 0.28, b.r * 0.13, -0.55, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function render() {
    ctx.save();
    if (shakeTime > 0) {
      const sx = (Math.random() - 0.5) * shakeAmp * 2;
      const sy = (Math.random() - 0.5) * shakeAmp * 2;
      ctx.translate(sx, sy);
    }
    ctx.clearRect(-20, -20, W + 40, H + 40);

    // Subtle pastel polka dot wall inside jar
    ctx.fillStyle = "rgba(139,92,246,0.045)";
    for (let y = 26; y < H; y += 44) {
      for (let x = 22; x < W; x += 44) {
        ctx.beginPath();
        ctx.arc(x + ((y / 44) % 2) * 22, y, 2.5, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Beams (Gemini ultimate)
    for (const bm of beams) {
      const p = bm.life / bm.maxLife;
      ctx.save();
      ctx.globalAlpha = p;
      const thick = bubbleR * 2.6 * p;
      const g = bm.horiz
        ? ctx.createLinearGradient(0, bm.y - thick / 2, 0, bm.y + thick / 2)
        : ctx.createLinearGradient(bm.x - thick / 2, 0, bm.x + thick / 2, 0);
      g.addColorStop(0, "rgba(96,165,250,0)");
      g.addColorStop(0.5, "rgba(255,255,255,0.96)");
      g.addColorStop(1, "rgba(192,132,252,0)");
      ctx.fillStyle = g;
      if (bm.horiz) ctx.fillRect(0, bm.y - thick / 2, W, thick);
      else ctx.fillRect(bm.x - thick / 2, 0, thick, H);
      ctx.restore();
    }

    // Selected set
    const selSet = new Set(chain.map(b => b.id));

    // Draw chain line behind selected balls
    if (chain.length > 0) {
      const ai = AI_MAP[chain[0].type];
      ctx.save();
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.strokeStyle = "rgba(255,255,255,0.88)";
      ctx.lineWidth = 14;
      ctx.beginPath();
      chain.forEach((b, i) => i === 0 ? ctx.moveTo(b.x, b.y) : ctx.lineTo(b.x, b.y));
      if (dragging) ctx.lineTo(pointerPos.x, pointerPos.y);
      ctx.stroke();

      ctx.strokeStyle = ai.color;
      ctx.lineWidth = 7;
      ctx.stroke();
      ctx.restore();
    }

    // Draw balls
    for (const b of balls) {
      drawBall(b, selSet.has(b.id));
    }

    // Live chain count badge
    if (dragging && chain.length >= 2) {
      const last = chain[chain.length - 1];
      const badgeText = chain.length >= 6 ? `×${chain.length} ✨` : `×${chain.length}`;
      const bx = Math.max(36, Math.min(W - 36, last.x));
      const by = Math.max(30, last.y - bubbleR - 18);
      ctx.save();
      ctx.fillStyle = chain.length >= 3 ? AI_MAP[last.type].color : "rgba(39,34,58,0.65)";
      ctx.beginPath();
      ctx.roundRect(bx - 30, by - 14, 60, 26, 13);
      ctx.fill();
      ctx.fillStyle = "#fff";
      ctx.font = "900 13px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(badgeText, bx, by - 0.5);
      ctx.restore();
    }

    // Shockwaves
    for (const sw of shockwaves) {
      const p = sw.life / sw.maxLife;
      ctx.save();
      ctx.strokeStyle = sw.color;
      ctx.globalAlpha = p * 0.85;
      ctx.lineWidth = 6 * p;
      ctx.beginPath();
      ctx.arc(sw.x, sw.y, sw.r, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }

    // Particles
    for (const pt of particles) {
      const p = Math.max(0, pt.life / pt.maxLife);
      ctx.save();
      ctx.globalAlpha = p;
      ctx.fillStyle = pt.color;
      if (pt.star) {
        drawStar(pt.x, pt.y, pt.r * 1.45 * p, pt.r * 0.6 * p, 4);
        ctx.fill();
      } else {
        ctx.beginPath();
        ctx.arc(pt.x, pt.y, pt.r * p, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    }

    // Floaters
    for (const fl of floaters) {
      const p = Math.max(0, fl.life / fl.maxLife);
      ctx.save();
      ctx.globalAlpha = Math.min(1, p * 1.4);
      ctx.font = `900 ${fl.size}px -apple-system, "PingFang SC", system-ui, sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.lineWidth = 5;
      ctx.strokeStyle = "rgba(255,255,255,0.95)";
      ctx.strokeText(fl.text, fl.x, fl.y);
      ctx.fillStyle = fl.color;
      ctx.fillText(fl.text, fl.x, fl.y);
      ctx.restore();
    }

    ctx.restore();
  }

  /* ================= HUD Updates ================= */
  function updateHUD() {
    scoreVal.textContent = score.toLocaleString();
    const best = Math.max(getBest(mode), score);
    bestLabel.textContent = `BEST ${best.toLocaleString()}`;

    if (mode === "arcade" || mode === "rush" || mode === "quest") {
      const disp = Math.max(0, Math.ceil(timeLeft));
      timerVal.textContent = String(disp);
      const frac = Math.max(0, Math.min(1, timeLeft / modeTimeLimit));
      timerArc.setAttribute("stroke-dashoffset", String(CIRCUM * (1 - frac)));
      timerWrap.classList.toggle("warn", timeLeft <= 10 && state === "playing");
    } else if (mode === "moves") {
      timerVal.textContent = String(movesLeft);
      const frac = Math.max(0, Math.min(1, movesLeft / (MODE_META.moves.moves || 20)));
      timerArc.setAttribute("stroke-dashoffset", String(CIRCUM * (1 - frac)));
      timerWrap.classList.toggle("warn", movesLeft <= 4 && state === "playing");
    } else {
      timerVal.textContent = "∞";
      timerArc.setAttribute("stroke-dashoffset", "0");
      timerWrap.classList.remove("warn");
    }

    const fPct = feverActive ? (feverTimer / 10.0) * 100 : fever;
    feverFill.style.width = `${Math.max(0, Math.min(100, fPct))}%`;
    feverFill.classList.toggle("fever-on", feverActive);
    comboChip.textContent = combo >= 2 ? `${combo} 连击!` : "";

    skillFill.style.width = `${skillCharge}%`;
    const ready = skillCharge >= 100;
    skillBtn.classList.toggle("ready", ready);
    skillSub.textContent = ready ? "点击发动大招！" : `充能 ${Math.floor(skillCharge)}%`;
  }

  /* ================= Lifecycle ================= */
  function startGame() {
    sfx.unlock();
    state = "playing";
    questBar.classList.toggle("show", mode === "quest");
    applyTheme();
    resizeBoard();
    balls = [];
    particles = [];
    shockwaves = [];
    floaters = [];
    beams = [];
    chain = [];
    dragging = false;

    setupActiveTypes();
    score = 0;
    modeTimeLimit = MODE_META[mode].time || GAME_TIME;
    timeLeft = modeTimeLimit;
    movesLeft = MODE_META.moves.moves || 20;
    questLevel = 1;
    questTargetType = "";
    if (mode === "quest") {
      rollQuest(false);
    }
    combo = 0;
    comboTimer = 0;
    fever = 0;
    feverActive = false;
    feverTimer = 0;
    skillCharge = 35; // gentle head start so players feel the skill early!
    shakeTime = 0;
    shakeAmp = 0;
    maxChain = 0;
    poppedTotal = 0;
    maxCombo = 0;
    skillsUsed = 0;

    boardWrap.classList.remove("fever-glow");
    feverPill.classList.remove("active");
    startOverlay.classList.add("hidden");
    pauseOverlay.classList.add("hidden");
    resultOverlay.classList.add("hidden");

    refillBoard(true);
    updateHUD();
    sfx.chime(587.33, 0.14, 0.08, "triangle");
    setTimeout(() => sfx.chime(880, 0.18, 0.08, "sine"), 70);
  }

  function endGame() {
    state = "over";
    dragging = false;
    chain = [];
    timerWrap.classList.remove("warn");
    sfx.finish();

    const prevBest = getBest(mode);
    const isNew = score > prevBest && score > 0;
    if (isNew) setBest(mode, score);

    const ai = AI_MAP[partnerId];
    let rank = "C";
    if (score >= 45000) rank = "SSS";
    else if (score >= 30000) rank = "SS";
    else if (score >= 18000) rank = "S";
    else if (score >= 10000) rank = "A";
    else if (score >= 4500) rank = "B";

    document.getElementById("newBestTag").classList.toggle("hidden", !isNew);
    document.getElementById("rankBadge").textContent = rank;
    document.getElementById("resultQuote").textContent = `${ai.name}：「${ai.endQuote}」`;
    document.getElementById("resScore").textContent = score.toLocaleString();
    document.getElementById("resBest").textContent = Math.max(prevBest, score).toLocaleString();
    document.getElementById("resMaxChain").textContent = maxChain;
    document.getElementById("resPopped").textContent = poppedTotal;
    document.getElementById("resMaxCombo").textContent = maxCombo;
    document.getElementById("resSkills").textContent = skillsUsed;
    resultOverlay.classList.remove("hidden");
    updateHUD();
  }

  function togglePause() {
    if (state === "playing") {
      state = "paused";
      pauseOverlay.classList.remove("hidden");
    } else if (state === "paused") {
      state = "playing";
      pauseOverlay.classList.add("hidden");
    }
  }

  function backToMenu() {
    state = "menu";
    pauseOverlay.classList.add("hidden");
    resultOverlay.classList.add("hidden");
    startOverlay.classList.remove("hidden");
    questBar.classList.remove("show");
    activeTypes = AI_LIST.map(a => a.id);
    buildPicker();
    applyTheme();
  }

  document.getElementById("startBtn").addEventListener("click", startGame);
  document.getElementById("playAgainBtn").addEventListener("click", startGame);
  document.getElementById("restartFromPauseBtn").addEventListener("click", startGame);
  document.getElementById("resumeBtn").addEventListener("click", togglePause);
  document.getElementById("pauseBtn").addEventListener("click", togglePause);
  document.getElementById("backTitleBtn").addEventListener("click", backToMenu);
  document.getElementById("resultHomeBtn").addEventListener("click", backToMenu);
  skillBtn.addEventListener("click", useSkill);
  shuffleBtn.addEventListener("click", shuffleBalls);

  // PC keyboard shortcuts
  window.addEventListener("keydown", e => {
    if (e.code === "Space") {
      if (state === "playing") { e.preventDefault(); useSkill(); }
    } else if (e.key === "r" || e.key === "R") {
      if (state === "playing") shuffleBalls();
    } else if (e.key === "m" || e.key === "M") {
      const m = sfx.toggle();
      muteBtn.textContent = m ? "🔇" : "🔊";
    } else if (e.key === "Escape") {
      togglePause();
    }
  });

  /* ================= Main Loop ================= */
  let lastT = performance.now();
  function loop(now) {
    const rawDt = Math.min(0.05, (now - lastT) / 1000);
    lastT = now;

    drawBg(rawDt, now / 1000);

    if (state === "playing") {
      if (hitStop > 0) {
        hitStop -= rawDt;
      } else {
        const dt = rawDt;
        stepPhysics(dt);

        if (shuffleCooldown > 0) shuffleCooldown = Math.max(0, shuffleCooldown - dt);
        if (comboTimer > 0) {
          comboTimer -= dt;
          if (comboTimer <= 0) { combo = 0; comboChip.textContent = ""; }
        }
        if (feverActive) {
          feverTimer -= dt;
          if (feverTimer <= 0) {
            feverActive = false;
            fever = 0;
            boardWrap.classList.remove("fever-glow");
            feverPill.classList.remove("active");
          }
        }
        if (mode === "arcade" || mode === "rush" || mode === "quest") {
          timeLeft -= dt;
          if (timeLeft <= 0) {
            timeLeft = 0;
            endGame();
          }
        }
        if (shakeTime > 0) {
          shakeTime -= dt;
          if (shakeTime <= 0) shakeAmp = 0;
        }
        updateHUD();
      }
    } else if (state === "menu") {
      // Gentle living board preview behind menu
      stepPhysics(rawDt);
    }

    // Update transient VFX
    particles = particles.filter(p => {
      p.life -= rawDt;
      p.x += p.vx * rawDt;
      p.y += p.vy * rawDt;
      p.vy += 420 * rawDt;
      return p.life > 0;
    });
    shockwaves = shockwaves.filter(s => {
      s.life -= rawDt;
      s.r += (s.maxR - s.r) * Math.min(1, rawDt * 12);
      return s.life > 0;
    });
    floaters = floaters.filter(f => {
      f.life -= rawDt;
      f.y += f.vy * rawDt;
      f.vy *= Math.pow(0.94, rawDt * 60);
      return f.life > 0;
    });
    beams = beams.filter(bm => {
      bm.life -= rawDt;
      return bm.life > 0;
    });

    syncBoardSize(false);
    render();
    requestAnimationFrame(loop);
  }

  /* ================= Boot ================= */
  applyTheme();
  buildPicker();
  resizeBoard();
  refillBoard(true);
  updateHUD();
  requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""

final_html = html_template.replace("/*SPRITE_PLACEHOLDER*/", sprites_js)
html_path = os.path.join(out_dir, "index.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(final_html)

readme = """# AI娘连线茶话会 (AI-chan Pop!)

一款以 **GPT娘 / Claude娘 / DeepSeek娘 / Gemini娘** 为主角的移动端优先休闲物理连线消除小游戏，纯 HTML5 Canvas 打造，无需安装任何运行环境，打开浏览器即可畅玩！

## 玩法简介
- **基本操作**：滑动/拖拽连接 **3个以上** 同款AI娘即可消除得分。
- **彩虹万能Token**：单次连线 **6个以上** 会生成 ✨ 彩虹Token，点击即可爆破周围一片泡泡！
- **FEVER 模式**：持续消除攒满能量条后进入狂热模式（**得分×2**，限时模式下还会 **+3秒**）。
- **五大模式**（各自独立保存最高分）：
  - `60秒挑战`：经典限时冲刺，FEVER +3秒，冲刺 `SSS` 评级。
  - `极速三色`：场上仅出现3位AI娘（含当前伙伴），45秒爽快拉出超长连线。
  - `步数挑战`：不限时共20步，大招与彩虹Token不消耗步数，策略冲高分。
  - `委托任务`：完成指定角色消除委托，奖励 `+8秒` 与额外加分并不断升级。
  - `摸鱼无尽`：无时间无步数限制，随时随地解压连线。

## 四位AI娘与专属大招
| 角色 | 技能 | 效果 |
| --- | --- | --- |
| **GPT娘** | 万物生成 | 随机将场上10枚泡泡同化为GPT娘，轻松拉出超级长链 |
| **Claude娘** | 长文整理 | 优雅清除中央大片区域泡泡并附带整理加分倍率 |
| **DeepSeek娘** | 深度推理 | 锁定场上数量最多的角色全屏爆破，倍率最高 |
| **Gemini娘** | 多模态双星 | 发射十字星光光束消除一整行与一列，并生成彩虹Token |

## 目录结构
```text
AI娘连线茶话会/
├── index.html          # 单文件完整版（已内嵌全部优化角色立绘，双击即玩）
├── assets/             # 四位AI娘 320×320 透明背景 PNG 立绘原素材
│   ├── gpt.png
│   ├── claude.png
│   ├── deepseek.png
│   └── gemini.png
└── README.md
```

## 本地游玩 & 网页部署
1. **放到你的游戏目录**：将整个 `AI娘连线茶话会` 文件夹解压到 `D:\\Game development\\` 下。
2. **本地直接游玩**：双击 `index.html`，或用 VS Code Live Server / `python -m http.server 8000` 启动后手机同一局域网访问。
3. **上线公网网页**：直接把 `index.html`（或整个文件夹）拖放到 Cloudflare Pages、Vercel、Netlify 或推送到 GitHub Pages 即可手机随时访问游玩。

## 操作说明
- **手机端**：单手滑动连线、点击彩虹Token、底部按钮释放大招与摇匀。
- **PC端**：鼠标拖拽连线、`Space` 释放大招、`R` 摇匀泡泡、`M` 静音、`Esc` 暂停。
"""

zip_path = os.path.join(out_dir, "AI娘连线茶话会.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(html_path, "AI娘连线茶话会/index.html")
    zf.writestr("AI娘连线茶话会/README.md", readme)
    for name in ("gpt", "claude", "deepseek", "gemini"):
        zf.write(os.path.join(png_dir, f"{name}.png"), f"AI娘连线茶话会/assets/{name}.png")

print(f"HTML size: {os.path.getsize(html_path):,} bytes")
print(f"ZIP  size: {os.path.getsize(zip_path):,} bytes")
