---
name: shad-yt-skill
description: >-
  Universal, 100% organic (zero paid ads) YouTube viral growth & studio automation
  master skill for any YouTuber. Given a video folder and YouTube channel URL,
  it runs end-to-end video/channel audit (/yt-audit, /yt-viral), pacing &
  full-frame 9:16 Shorts editing (/yt-edit, /yt-shorts), 100/100 packaging & Nano
  Banana thumbnail/banner generation (/yt-package), search SEO, >=12s chapters &
  7-language subtitles (/yt-seo, /yt-chapters), channel-data schedule planning
  (/yt-plan), browser upload/scheduling automation, and comment-loop + retention
  optimization (/yt-comment, /yt-retention).
---

# `shad-yt-skill` — Universal Organic YouTube Viral Engine

**Core Mandate:** Grow any YouTube channel from **0 subscribers** or existing baselines **100% organically** (zero paid promotion, zero spam/sub4sub). Every decision optimizes **CTR (Packaging)**, **AVD (Hook + Retention)**, **Search & Multi-Language Discovery**, and **Comment Velocity**.

---

## Universal Intake (Ask Only 2 Things First)
When invoked for any creator or video:
1. **Video Folder Path:** Directory containing the video(s) (`.mp4`, optional `.srt`/audio).
2. **YouTube Channel / Studio URL:** Public channel URL (`youtube.com/@...`) and/or YouTube Studio URL (`studio.youtube.com/channel/...`).

*(Optional: If they have a Retention CSV from `Studio → Analytics → Engagement`, collect it for Phase 7.)*

---

## Phase 1: Video Folder & Channel Deep Audit (`/yt-audit` + `/yt-viral`)
1. **Inspect Video Folder:** Run the bundled probe script to check resolution, fps, duration, audio, `.srt` presence, and extract a timeline contact sheet:
   ```bash
   python3 scripts/yt_folder_probe.py "<VIDEO_FOLDER>"
   ```
   Visually inspect the generated timeline grid with `read_file` to catch awkward intros, black frames, or watermark issues.
2. **Audit Channel History & Outliers:**
   - If the channel has **>= 4 published videos**, collect public video stats (`yt-dlp --flat-playlist -J` or browser inspection) and run:
     ```bash
     python3 ~/.gemini/config/skills/yt-viral/swipe.py collected.json --min 2.0
     ```
     Identify the channel's median views, best-performing **title formulas**, upload cadence, and viewer peak times (`Studio → Analytics → Audience → When your viewers are on YouTube`).
   - If **0-subscriber / brand-new channel**, enforce the **Zero-Sub Cold Start Rules**:
     - **DO NOT** spam links in random WhatsApp/Facebook groups (10-second bounce kills AVD and stops Browse impressions).
     - **DO NOT** delete/re-upload during the first 48–72 hours (YouTube's initial micro-audience test window).
     - Target **Search + Suggested + Shorts Funnel** first.

---

## Phase 2: Viral Editing, Hook Audit & Full-Frame Shorts (`/yt-edit` + `/yt-shorts` + `/yt-retention`)
1. **Transcript & Dead-Air Trim (`/yt-edit`):**
   - If `.srt` exists (or generate via `whisper`), run:
     ```bash
     python3 ~/.gemini/config/skills/yt-edit/deadair.py "<TRANSCRIPT_SRT>" --floor 0.35
     ```
   - Trim dead air (`>0.35s`), filler cues, and retakes while keeping natural breath.
2. **First-15-Second Hook Check (`/yt-retention` + `hookscore.py`):**
   - Check the first 15 seconds visually and in script. Never bury a 0-sub channel under a slow 15s+ static logo before narration starts; keep any studio reveal under ~4–5s or start narration immediately.
   - Score spoken opening hooks with:
     ```bash
     python3 ~/.gemini/config/skills/yt-script/hookscore.py "<OPENING_LINE>"
     ```
3. **Cut 3 Full-Frame `16:9`-in-`9:16` Viral Shorts (`/yt-shorts`):**
   - Pick 3 self-contained `25–45s` moments (complete opening thought + turn/reveal + strong ending line).
   - **CRITICAL FRAMING RULE:** Never center-crop a `16:9` cinematic frame into `9:16` if it cuts off subjects or burned-in subtitles! Instead, place the **full `16:9` frame (`1080x608`)** centered at `y=656` on a `1080x1920` canvas over a synced darkened/blurred (`gblur=sigma=28`) background, framed with thin gold borders, a bold 2-line **top hook headline**, and a bottom **`WATCH FULL VIDEO ↙`** CTA pill.

---

## Phase 3: Packaging, Nano Banana Thumbnail & Channel Branding (`/yt-package`)
1. **Title + Thumbnail Pairing (`title.py`):**
   - Generate 10 candidate titles, score all with `title.py`, and pick a **95–100/100** winner:
     ```bash
     python3 ~/.gemini/config/skills/yt-package/title.py --title "<TITLE>" --thumb "<2-3 WORD THUMB>"
     ```
   - **Rules:** `<=60` chars desktop, subject intact in first `40` chars mobile, `<=2` all-caps words, concrete number/name/date, **zero word overlap** between title and thumbnail, max **3 words** on thumbnail.
2. **Generate High-CTR Poster / Thumbnail via Nano Banana (`image-generator`):**
   - Invoke the `image-generator` subagent to create a `16:9` high-contrast thumbnail with atmospheric dark space on one side for bold **2–3 word** typography and the dramatic hero subject on the other.
   - Convert/crop to exact **`1280x720`** PNG/JPG (`< 2 MB`) and visually verify via `read_file`.
3. **Channel Banner (`2560x1440`):**
   - If the channel lacks a banner, generate one via `image-generator` with all text strictly inside the **`1546x423` center mobile safe zone**, scale to `2560x1440` (`< 6 MB`), and verify via `read_file`.

---

## Phase 4: Search SEO, Validated Chapters & Multi-Language Global Reach (`/yt-seo` + `/yt-chapters`)
1. **Chapters Validation (`/yt-chapters`):**
   - Run `chapters.py` on `.srt`:
     ```bash
     python3 ~/.gemini/config/plugins/youtube-agent/skills/yt-chapters/chapters.py "<TRANSCRIPT_SRT>" --target 5
     ```
   - **Hard Rules (never break or chapters silently vanish):** Starts at `00:00`, `>= 3` chapters, every chapter **`>= 12s`** (10s minimum + 2s safety margin), titles 3–5 words.
2. **Search-First Description & Tags (`/yt-seo`):**
   - Write 3 real search queries viewers type. Ensure the **Title** and **first 2 lines of Description** (above `...more`) naturally contain those exact terms.
   - Add Chapters, Sources/Credits, **3 relevant Hashtags** at the bottom, and **15 targeted disambiguation Tags**.
3. **Multi-Language `.srt` Subtitles + Automatic Dubbing (Massive Organic Multiplier):**
   - Time-sync and translate `.srt` subtitles into the top global/Asia-Pacific/MENA growth languages relevant to the niche (e.g., **English, Hindi, Arabic, Urdu, Indonesian, Turkish, Bengali, Spanish/Portuguese**) plus localized video Titles.
   - Upload all `.srt` tracks in YouTube Studio → Subtitles so YouTube indexes every language in local search.
   - In `Settings → Channel → Advanced settings`: enable **Automatic dubbing**, keep **Clips** enabled, set **Not Made for Kids**, and **disable** `Video quality enhancements` if the video is already custom-graded/mastered.

---

## Phase 5: Channel-Data Schedule Planning (`/yt-plan`)
1. **Determine Optimal Publish Slot:**
   - **Existing Channel:** Publish **1–2 hours before** the darkest purple bars in `Studio → Analytics → Audience → When your viewers are on YouTube`, matching the channel's best-performing day.
   - **New Channel (0 Subs):** Use audience-timezone sweet spots (e.g., **5:30 PM – 8:30 PM IST** on Tue/Thu/Sat for India + MENA + Europe + US morning overlap; **7:00 PM IST** for Shorts).
   - **4K Processing Buffer:** Upload and schedule **at least 2–3 hours before** go-live so 4K VP9/AV1 processing and Checks (`No issues found`) finish cleanly.
2. **Weekly Funnel Cadence:**
   - **Anchor Long-Form** (Day 1) → **Short #1** (`+2 days`) → **Short #2** (`+4 days`) → **Short #3** (`+6 days`), linking every Short's **Related Video** directly to the Anchor.

---

## Phase 6: Browser Automation Upload & Setup (`browser` subagent)
Delegate to the `browser` subagent to execute directly in YouTube Studio (never fabricate clicks):
1. Verify/set `Settings → Channel` (Country, Keywords, Not Made for Kids, Automatic dubbing ON, Video quality enhancements OFF, check Feature eligibility Tier 2 & Tier 3).
2. Publish `Customization → Profile` (Banner, Profile pic, Watermark, SEO About description).
3. Upload Anchor video, custom Nano Banana Thumbnail, SEO Description + Chapters, 15 Tags, AI/synthetic disclosure if applicable, assign/create **Playlist**, add **End Screen** (Subscribe + Playlist/Video), publish **Multi-Language `.srt` Subtitles**, and **Schedule** at the planned Date/Time.
4. Upload & **Schedule** all 3 Shorts (`#shorts` in title, Related Video linked to Anchor if Tier 3 verified).

---

## Phase 7: Comment-Loop Engine & 48-Hour Retention Loop (`/yt-comment` + `/yt-retention`)
1. **Drive Maximum Comments Organically:**
   - Post & **Pin** a specific, opinion/curiosity-triggering question immediately at go-live (never generic "like & subscribe").
   - Reply to **every comment within the first 60 minutes** to spark threads.
2. **Triage & Reply Rules (`/yt-comment`):**
   - Sort comments into **Questions** (answer in sentence 1, note repeats for next video), **Corrections** (thank plainly if right), **Praise** (specific `<30 word` reply, never copy-paste), and **Bait** (ignore completely). Heart generously.
3. **48–72 Hour Retention Audit (`/yt-retention`):**
   - Export `Audience retention` CSV from Studio and run:
     ```bash
     python3 ~/.gemini/config/skills/yt-retention/retention.py retention.csv --transcript "<TRANSCRIPT_SRT>"
     ```
   - Diagnose the **single biggest leak** (`HOOK LEAK` >25% drop in first 30s, `CLIFFS`, or `SLIDE`) and apply the fix to the next upload.

---

## The Gate
Always present a clear summary of what was audited, fixed, generated, scheduled, and any 1-time user action needed (e.g., Tier 3 Advanced features verification), ending with: **ship it, or change it?**
