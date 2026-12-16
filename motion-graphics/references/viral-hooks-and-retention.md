# Viral Hooks, High Animation Density, Talking Avatar and Ironclad Sync

## 1. High-Retention Hook Architecture (Short vs. Long Videos)

Never open with a logo intro or slow fade-in. Automatically extract the sharpest **problem statement or curiosity question** from the user's audio or clips:

- **Short Videos (0 to 3 Seconds):** Frame-1 pattern interrupt + sharp pain-point or comparison question (*"Is there a free tool better than Claude AI?"*, *"Still paying for 5 AI tools?"*).
- **Long Videos (0 to 15 Seconds):** `0 to 3 s` Pattern Interrupt Problem Hook -> `3 to 8 s` Visual Proof Teaser -> `8 to 15 s` Open-Loop Promise.

## 2. Fast Pacing and High Animation Density

- **2.0 to 3.5 Second Scene Rhythm:** Never hold a static or slow scene for 8 to 12 seconds. Change visual composition, camera scale (`Zoom-In` / `Zoom-Out`), or motion-graphics layer every `2.0 to 3.5 seconds` synced to each spoken clause.
- **85%+ Motion Graphics Energy:** Pack every beat with real layered animation - spring-physics cards (`easeOutBack`), kinetic typography slams, 3D floating icons, directional whip-pans, zoom-in/zoom-out punches, and animated pointers. Show original screen clips ONLY on key proof moments, full-screen and clearly zoomed.

## 3. Selective English-Only Captions (Not Everywhere)

- **No Wall-to-Wall Subtitles:** Never clutter the entire video with continuous captions.
- **English Emphasis Only:** Render crisp, high-contrast **English captions** (`2 to 5 words max`, e.g., `"CLICK SEND"`, `"FREE AI HUB"`, `"ZERO COST"`) ONLY when emphasizing a hook, button action, number, tool name, or CTA.

## 4. Zero-Drift Audio-Video and Event-Driven SFX Sync (`+-0.015 s`)

1. Convert all VFR screen recordings to strict CFR (`-fps_mode cfr -r 30`) before editing.
2. For generated voiceovers, generate **per-scene audio clips** and stitch them programmatically to record exact sample-accurate scene boundaries into `timeline_events.json`. For user-supplied audio, run `faster-whisper` (`word_timestamps=True`) or `scripts/extract_word_beats.py`.
3. Drive BOTH visual animations AND attack-offset-calibrated SFX from that **exact same `timeline_events.json`**, and run `scripts/verify_av_sync.py` before delivering.

## 5. Selective Talking Avatar (Smart Show / Auto-Hide)

- Show the audio-reactive **Talking Avatar** ONLY where human presence boosts engagement (Opening Hook, sharp reactions, key transitions, and closing CTA).
- **Auto-Hide Rule:** Smoothly slide out and hide the avatar during full-screen zoomed UI demos, magnifying-glass inspections, and dense motion graphics so nothing ever blocks the screen.
