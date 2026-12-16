# Long-Form Multi-Chunk Consistency Architecture (3+ Minute Videos)

When editing long videos (3–15+ minutes) or iteratively editing a project across multiple sessions/chunks (e.g., Chunk 1: `0:00–3:00`, Chunk 2: `3:00–6:00`), **visual and audio consistency MUST NEVER break**.

## 1. Mandatory `style_bible.json` (Locked Before Rendering Chunk 1)
Create `<project>/plan/style_bible.json` at project kickoff and load it on **every single chunk**:
```json
{
  "project": "ai-voice-documentary",
  "aspect": "9:16",
  "resolution": [1080, 1920],
  "fps": 24,
  "worlds": {
    "primary": { "bg": "#EFE6D5", "text": "#1A1816", "accent": "#FFE600" },
    "contrast": { "bg": "#08080A", "text": "#FFFFFF", "accent": "#D92027" }
  },
  "fonts": {
    "headline_serif": "Noto Serif Devanagari Bold",
    "body_sans": "Noto Sans Devanagari Regular",
    "mono_hud": "DejaVu Sans Mono Bold"
  },
  "grain_seed": 42,
  "audio_lufs": -14.0,
  "audio_tp": -1.5,
  "used_styles_history": []
}
```

## 2. Zero-Drift Chunk Rules
1. **Exact Speech-Onset Cut Lock:** Never guess cut timestamps. Run `scripts/extract_word_beats.py` on each chunk's audio so every scene transitions on the exact **speech onset (`±0.03 s`)**, never during the tail of the previous sentence.
2. **Global Style Rotation Ledger:** Record every used style ID (from `65-motion-styles.md`) in `style_bible.json -> used_styles_history` so Chunk 2 never repeats the exact props or layouts of Chunk 1.
3. **Seam-Gate Check (Between Chunks):**
   - Extract the **last frame** of Chunk N and the **first frame** of Chunk N+1 (`ffmpeg -sseof -0.1`) and verify matching color temperature, grain density, and safe-zone margins.
   - Verify the ambient music bed continues smoothly across the seam (crossfade `0.35 s` at the join point) and run a single unified `loudnorm=I=-14:TP=-1.5` pass over the stitched master audio.
4. **Session Continuity (`PROGRESS.md`):** Update `PROGRESS.md` after every chunk with exact timecodes completed, asset paths, and pending edits so a fresh chat session resumes seamlessly.
