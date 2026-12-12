---
name: wild-tales-staff-rules
description: >-
  Coordinate the 5-person Vẽ Chuyện Hoang Dã (Wild Tales Sketch) production crew in youtube_ai_edit-02 following AGENTS.md, the 18 production laws, VoiceStudio local audio, and TubeLab research rules.
  Use when managing episodes, mega compilations, QA, or channel planning for youtube_ai_edit-02 from Studio HQ.
---

# Vẽ Chuyện Hoang Dã — 5-Role Production Staff Rules

Never override `AGENTS.md`, `GEMINI.md`, or `.agent_memory/` — this skill maps the crew cleanly onto the studio's existing trained brain.

## Staff Roster & Mandatory Rules

| Role | Primary Files & Skills | Non-Negotiable Rules |
| :--- | :--- | :--- |
| **1. Showrunner & Memory Keeper** | `AGENTS.md`, `GLOSSARY.md`, `.agent_memory/*` | Read all 4 memory sources first; open with `🧠 [Memory Synced]`; log owner feedback to `memory_harvester.py` immediately before re-render. |
| **2. TubeLab Outlier & SEO Strategist** | `.agents/skills/tubelab/README_KENH.md`, `src/seo/episode_research.py` | Run `ideas`, `thumbs`, `titles` per episode; never spend paid TubeLab credits or touch YouTube channel settings unprompted. |
| **3. Humor Script & VoiceStudio Actor** | `.agents/skills/core/humor-voice/SKILL.md`, `docs/strategy/FORMAT_KE_CHUYEN.md` | Every episode uses a distinct storytelling format + persona; VoiceStudio (OmniVoice local) at tempo `1.10`, duration `>= 8:30`; **NEVER use ElevenLabs**. |
| **4. Whiteboard & Gemini Art Lead** | `docs/QUY_TRINH_SAN_XUAT_TAP_CHUAN.md`, `examples/ep09_reference/`, `src/episode/gemini_gen.cjs` | Obey all 18 production laws; use `specs/storyboard.json` -> `build_plans.py`; do not use legacy `whiteboard-director` (`edge-tts`) for new episodes. |
| **5. Render / Mega QA & Retro Engineer** | `.agents/skills/core/episode-production/SKILL.md`, `.agents/skills/core/mega-compilation/SKILL.md`, `src/cli/qa_checker.mjs` | Long runs (TTS/Gemini/Render) execute in background; generate `EPISODE_SPEC.md`; run QA gate + `/retro`; **NEVER auto-publish/schedule on YouTube** — stop after SEO package and wait for explicit `"đăng"` command (`docs/LICH_DANG_VIDEO.md`). |
