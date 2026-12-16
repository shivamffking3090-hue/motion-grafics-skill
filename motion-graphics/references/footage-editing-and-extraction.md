# User Footage Editing & Key-Moment Extraction Guide

When the user provides **raw video footage** (talking-head clips, screen recordings, product demos, or B-roll), do not replace it with generic slides. Edit the footage directly and weave motion graphics around it.

## 1. Key-Moment Extraction Pipeline
1. **Transcribe & Index:** Run `faster-whisper` (or `ffmpeg silencedetect`) on the user's video to map every sentence and pause.
2. **Detect Visual Peaks:** Run `ffmpeg -i input.mp4 -vf "select='gt(scene,0.28)',showinfo"` to locate natural cuts, UI clicks, or camera shifts.
3. **Extract & Highlight Important Moments:**
   - **Callout Freeze-Frame:** Hold a critical frame for `0.6–1.2 s`, dim the background (`60%`), draw a crisp **Magnifying Loupe (#37)** or **Neo-Brutalist Selection Box (#29)** over the important region, and animate a hand-drawn arrow + short label.
   - **Punch-In Focus Zoom:** Smoothly ramp scale from `100%` → `115–130%` (`easeOutCubic`, `250 ms`) centered on the speaker's face or the active UI element during key emphasis words.
   - **Split-Screen / Picture-in-Picture Proof:** Shrink the raw footage into a sleek rounded card (`16 px` radius, drop shadow) while animated charts, logos, or fetched web proof slide in beside it.

## 2. Subject Cutouts & Text-Behind-Subject
- **Video Matting:** Use `RobustVideoMatting (RVM)` for fast CPU video foreground/background separation, or `rembg (u2netp)` / `SAM2-tiny` for still cutouts.
- **Layer Order:** `[Original Background / Custom Grade]` → `[Kinetic Giant Keyword Text]` → `[Foreground Subject Matte (feathered 1.5 px, eroded 1 px to kill edge halos)]` → `[Subtle Film Grain]`.

## 3. Jump Cuts & Pacing Polish
- Strip dead air longer than `0.35 s` on high-intensity reels (levels 4–5); keep natural `0.25–0.45 s` breaths on documentary/explainer edits (levels 2–3).
- Cover every hard jump-cut with either a `108%` punch zoom, a B-roll cutout, a kinetic typography intertitle, or a `0.14 s` whip-pan blur.


## 4. Multi-Clip Queue Protocol ("Yes" Intake → "Final Edit")
Users frequently upload multiple raw clips one by one (anywhere from 10 seconds to 5+ minutes each) across several messages before editing begins.

### Intake Behavior (Before "Final Edit")
- Append each uploaded clip to `<project>/plan/clip_queue.json`:
  ```json
  {
    "status": "COLLECTING",
    "clips": [
      { "index": 1, "file": "assets/footage/clip_01.mp4", "duration_s": 12.4, "res": "1080x1920", "fps": 30 },
      { "index": 2, "file": "assets/footage/clip_02.mp4", "duration_s": 68.2, "res": "1080x1920", "fps": 30 }
    ]
  }
  ```
- **Response Rule:** Keep the reply ultra-brief—just confirm *"Yes"* with the clip count & duration, and wait for the next clip. Never trigger heavy rendering or long plans until the user explicitly triggers **`Final Edit`** / **`एडिट फाइनल`** / **`फाइनल एडिट`**.

### Final Edit Assembly Pipeline (On "Final Edit")
1. **Audit & Arrange:** Inspect all clips in `clip_queue.json`, verify logical story flow, and trim dead air/stumbles.
2. **Unified Normalization:** Scale/letterbox/reframe all clips to one target canvas (`style_bible.json` resolution & fps) and match exposure/color tone so cuts between clips feel seamless.
3. **Motion Graphics Injection:** Add intro hook, key-moment freeze-frame callouts, magnifying loupes, animated titles, kinetic captions, and non-repeating transitions between clips.
4. **Master Audio & QA:** Run one unified `-14 LUFS` loudness master across the entire assembled timeline, inspect the full contact sheet, and render the final MP4.


## 5. Pro-YouTuber Screen Recording & Click-Highlight Protocol
When editing tutorial or screen-recording clips:
- **Keep Only Main Action Moments:** Aggressively trim idle/blank screen time or slow waiting frames; keep only the exact moments showing *where to click* and *what happens next*.
- **Dynamic Click-Target Zoom:** Never display raw screen recordings flatly. Smoothly zoom in (`125%–165%`, `easeOutCubic`) directly onto the button/menu being tapped, framed inside a clean rounded device bezel or subtle blurred backdrop.
- **Animated Click Circle & Spotlight:** At the exact tap/click frame, draw a glowing **animated expanding ring/circle** + optional curved arrow and dim the surrounding screen slightly (`30–40%`) so the viewer's eye locks instantly onto the clicked button (paired with a crisp UI click/pop SFX).


## 6. 80/20 Motion-Graphics-First Rule (Never Dump Raw Screen Recordings!)
- **Default Ratio:** Keep **80% Custom Motion Graphics** (animated Google search bar typing, bento feature cards, floating model cards, side-by-side battle UI, automation node graphs, kinetic typography) and only **20% Raw Video Proof** (tight `1.5–2.5 s` zoomed-in proof cards extracted from the user's recording to prove it's real).
- **Never Play Raw Recordings Flat:** Never leave a raw screen recording running uncut for > 3 seconds. Turn every concept the speaker describes into a custom animated visual.
- **Studio Voice Replacement Option:** If the user's raw screen-recording mic has room echo, background noise, or low volume, offer/generate a **clean studio narrator voiceover** (via TTS / ElevenLabs) matching the exact script so the video sounds like a top-tier YouTube production.
