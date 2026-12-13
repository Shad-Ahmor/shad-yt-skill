---
name: shad-yt-skill
description: Multipurpose modular YouTube operations router for @GDLVisionStudio. Enforces a token-saving Purpose Gate before loading only the exact task sub-skill.
---

# shad-yt-skill (Modular Router)

This is a **multipurpose, token-efficient YouTube operations hub**. Never load all sub-skills at once.

## 🔒 Mandatory Token-Saving Purpose Gate (Ask First!)
Before executing any YouTube upload, scheduling, audit, or planning task, **confirm the exact purpose and scope with the user in 1–2 short lines** (unless already crystal clear in the current prompt), then **read ONLY the single matching sub-skill**:

| Task / Purpose | Sub-Skill to Load | Path |
| :--- | :--- | :--- |
| Upload & schedule 16:9 full episodes | **`shad-yt-upload-long`** | `shad-yt-upload-long/SKILL.md` |
| Batch upload & schedule 9:16 Shorts | **`shad-yt-upload-short`** | `shad-yt-upload-short/SKILL.md` |
| 48h IST calendar & YPP milestone math | **`shad-yt-plan`** | `shad-yt-plan/SKILL.md` |
| Studio vs local audit & claim/Tier-3 check | **`shad-yt-audit`** | `shad-yt-audit/SKILL.md` |
| Titles, Hindi/Urdu SEO, sources & SRT | **`shad-yt-seo`** | `shad-yt-seo/SKILL.md` |
| Pinned comments & viewer replies | **`shad-yt-comment`** | `shad-yt-comment/SKILL.md` |
| Instagram Reel (1/day) & Story funnel | **`shad-yt-promo-ig`** | `shad-yt-promo-ig/SKILL.md` |

## Global Non-Negotiables
1. **Idempotent Studio Check:** Reconcile `Content -> Videos` / `Shorts` before uploading — never duplicate.
2. **24h Daily-Limit Stop Gate:** If `Daily upload limit reached` appears, stop immediately and wait 24 hours.
3. **Zero-Claim Audio:** Use `/sarvam-tts-automation` for future Blender/Quranic audio; never scrape YouTube recitations.
