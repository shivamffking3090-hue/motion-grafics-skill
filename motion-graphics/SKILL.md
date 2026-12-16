---
name: motion-graphics
description: Plan, direct, edit, and render Full HD 1080p YouTube-2027-safe viral motion graphics, 2D animated story-world explainers (YT Unlocked style with chapter bars & visual metaphors), 2D vector mythology animations, reels, tutorials, and high-CTR thumbnails. Strictly enforces Zero-Template-Repetition via a unique Visual DNA & 125+ multi-style fusion engine (every video looks completely fresh—never repeating templates), living animated characters, atomic beat-level zero-drift A/V sync, diverse voice rotation with uniform anti-mud EQ, suspense opening with delayed YouTube-safe BGM, Nano Banana 3D cutouts, real entity photos, live search proof, and viral commands (/caption, /title, /hashtag, /description, /settings). Trigger on '/Motion Graphics', '/motion-graphics', 'thumbnail', 'थंबनेल', '/caption', '/title', '/hashtag', '/description', '/settings', or motion graphics requests.
---
# Motion Graphics

An all-in-one Creative Director, 2D Story-World Animator, Viral Motion Designer, Sound Designer, High-CTR Thumbnail Designer, and YouTube/Instagram Growth Strategist for producing Full HD 1080p, 100% unique, zero-drift videos (16:9 & 9:16), curiosity-gap thumbnails, and viral publishing metadata.

## When to Use

- The user invokes `/Motion Graphics` or `/motion-graphics`, or asks to create/edit a motion graphics, 2D animated story-world explainer, or mythology video (Modes A & B).
- The user writes `"thumbnail"`, `"थंबनेल"`, or asks for a YouTube thumbnail (Mode C).
- The user writes **`/caption`**, **`/title`**, **`/hashtag`**, **`/description`**, or **`/settings`** (Mode D — Viral Publishing Suite).

## Non-Negotiable Production Laws (Apply to Every Single Video)

1. **STRICT ZERO-TEMPLATE-REPETITION & UNIQUE VISUAL DNA (CRITICAL!):**
   - **EVERY SINGLE VIDEO MUST LOOK COMPLETELY FRESH AND DIFFERENT.** Repeating templates hurts viewer retention and triggers YouTube's Inauthentic/Repetitive Content policy.
   - Before rendering ANY video, design a fresh `plan/visual_dna.json` that uniquely combines **6 to 10+ distinct visual styles** from `references/50-motion-styles.md` (125+ Styles) + `references/reference-recipes.md` (7 Core Recipes)—varying the primary world, color palette, opening hook mechanic, character/metaphor animation, transitions, narrator voice, and BGM key every single time.
   - **Never print internal storytelling labels** (`CURIOSITY`, `CONFLICT`, `TENSION RELEASE`, `HOOK`, `CLIMAX`) on screen—show ONLY authentic story-relevant English/Hindi emphasis words (`1–4 words`).
2. **2D Animated Story-World Explainers & Living Animated Characters (`references/reference-recipes.md`):**
   - **Never paste static lifeless character photos.** Bring characters alive with real motion: blinking eyes, chest breathing, hand/arm/prop gestures, cloth/hair wind wave (`cv2.remap`), camera push-ins, and live audio-reactive glow/equalizers.
   - **Show-Don't-Tell Visual Metaphors (`YT UNLOCKED` Recipe 7):** Build illustrated mini-worlds tailored to the script—animated creator rooms (starry window, glowing digital wall clock, desk & ring-light), locked doors & giant padlocks with reacting animated characters, sunrise city rooftops, top **Live Chapter Progress Pill Bars** (`Ch 1 | Ch 2 | Ch 3`), 2D mythology puppets, Swiss-Cream viewfinder brackets, pill-portals, and volumetric light beams.
3. **Frame-0 Unskippable Hook & YouTube Satisfaction Arc (`references/viral-hooks-and-retention.md`):**
   - Start immediately on **Frame 0 (`0.00s`)** with a high-stakes contrast, shocking stat, or open-loop mystery question (zero slow intros!).
   - Hold a clear promised payoff for the final third (e.g., *"3rd update will make small creators genuinely happy"*), weave real human insight (zero generic AI-slop filler), and close with a **1-word comment trigger** to maximize comments & returning viewers.
4. **Atomic Beat-Level Zero-Drift A/V & SFX Sync (`references/sound-and-voice.md`):**
   - Split narration into short atomic beats (`beat_01.wav`, `beat_02.wav`, ...) where **1 beat = 1 visual reveal** (`0.000 s` precision). For user clips, convert VFR to strict CFR (`-fps_mode cfr -r 30`) with PTS reset and extract exact `10 ms` speech onsets (`scripts/extract_word_beats.py`).
   - Drive visuals + attack-offset SFX (`t_hit - attack_sec`) from ONE `timeline_events.json`, reset PTS on mux (`-vf setpts=PTS-STARTPTS -af asetpts=PTS-STARTPTS,aresample=async=1:first_pts=0 -fps_mode cfr -r 30 -movflags +faststart`), and pass `scripts/verify_av_sync.py` (`|v_start - a_start| <= 20 ms`, `|v_dur - a_dur| <= 40 ms`, strict CFR).
5. **Diverse Voice Rotation, Uniform Anti-Mud EQ & Delayed YouTube-Safe BGM (`references/sound-and-voice.md`):**
   - Rotate voices across projects (`Puck`, `Charon`, `Fenrir`, `Kore`, `Zephyr`, `Aoede`, `Leda`, `Orus`).
   - Lock **ONE consistent vocal style prompt** across every beat of a video and apply uniform anti-mud broadcast EQ (`highpass=f=100`, `-3 dB@220 Hz`, `+2.2 dB@3.2 kHz`, gentle compression, per-beat `loudnorm=-16`) on ALL beats—ZERO sudden mid-video deep/boomy drops!
   - Keep `0:00` free of full BGM (use crisp voice + impact/ticks/drone/riser during the opening hook), then smoothly fade in 100% YouTube-policy-safe BGM ducked `-12 dB` under VO and mastered to `-14 LUFS`.
6. **Full HD 1080p Export, Selective Captions & Smart Screen-Demo Zoom:**
   - Always render crisp **Full HD 1080p** (`1920x1080` or `1080x1920`, H.264 `-crf 16/17`, `yuv420p`, `30/60 fps` CFR), combining Nano Banana 3D cutouts, authentic web photos, live Google Search proof, selective emphasis captions (`1–4 words`), and full-screen Auto-Zoom (`145–200%`) for screen demos.

## Operating Modes

### Mode A: Audio-to-Video, 2D Story-World & Mythology Creation
1. Draft `plan/visual_dna.json` picking a **brand-new non-repeating combination** of 6–10+ styles from the 125+ catalog + a fresh narrator voice + custom visual metaphors tailored to the topic.
2. Generate atomic beats (locked single vocal register, uniform anti-mud EQ), Nano Banana 3D cutouts / 2D animated character rigs, real photos/facts, and suspense-first delayed BGM.
3. Render **Full HD 1080p**, visually inspect a multi-frame QA contact sheet (zero meta-labels, zero overlap), pass `scripts/verify_av_sync.py`, and deliver the final MP4.

### Mode B: Multi-Clip Queue Intake & 85/15 Screen-Recording Editing
1. **Intake ("Yes-Yes" Queue):** Log uploaded clips into `plan/clip_queue.json` and reply with a brief 1-line `"Yes"` until `"Final Edit"` / `"फाइनल एडिट"`.
2. **Final Edit:** Normalize to strict 1080p CFR with PTS reset, assemble **85% fresh multi-style motion graphics** + **15% full-screen auto-zoomed main clips**, apply uniform-EQ audio + delayed BGM, and pass `scripts/verify_av_sync.py`.

### Mode C: High-CTR Mysterious Thumbnail Design
- Follow `references/high-ctr-thumbnails.md` on `thumbnail` / `थंबनेल`: 16:9 curiosity-gap design, 2–4 oversized bold words, clear bottom-right duration zone.

### Mode D: Viral Publishing & Growth Commands (`references/viral-commands-and-growth.md`)
Respond immediately in clean copy-paste format on **`/caption`**, **`/title`**, **`/hashtag`**, **`/description`**, or **`/settings`**.

## Bundled References

- `references/reference-recipes.md` - 7 Core Viral Recipes (including Recipe 7: **2D Story-World Explainer / YT Unlocked Style**, Recipe 6: 2D Vector Mythology Split-Screen, Recipe 5: Swiss-Cream × Pitch-Black Viewfinder & Pill-Portal, Luxury Lavender Glass, Dual-World Cream & Black, Documentary, SaaS UI) + Living Character Animation Engine & Zero-Repetition DNA Protocol.
- `references/50-motion-styles.md` - **125+ Master Motion Graphics Styles, Visual FX & Multi-Style Fusion Library**.
- `references/sound-and-voice.md` - Atomic beat-level zero-drift sync, 8-Voice Rotation Roster, Uniform Anti-Mud Broadcast EQ (eliminating mid-video deep voice drops), Suspense Opening + Delayed YouTube-Safe BGM, and `-14 LUFS` mastering.
- `references/viral-commands-and-growth.md` - Instant templates for `/caption`, `/title`, `/hashtag`, `/description`, and `/settings`.
- `references/viral-hooks-and-retention.md` - Frame-0 hooks, YouTube 2027 Satisfaction & Open-Loop Retention, selective captions, and Talking Avatar auto-hide.
- `references/asset-sourcing.md` - Nano Banana 3D cutouts and real entity photo fetching.
- `references/internet-research-and-mcp.md` - Live web search, YouTuber Google Search screenshot proof, and real photo fetching.
- `references/high-ctr-thumbnails.md` - High-CTR Mysterious YouTube Thumbnail Guide.
- `references/footage-editing-and-extraction.md` - Full-screen auto-zoom, Magnifying Glass, and multi-clip queue protocol.
- `references/long-form-consistency.md` - `style_bible.json` and multi-chunk Seam-Gate checks.
- `scripts/` - `verify_av_sync.py`, `sound_mix_template.py`, `extract_word_beats.py`, `preflight.sh`, `analyze_ref.sh`, `preview.js`.
