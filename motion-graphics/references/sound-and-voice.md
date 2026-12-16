# Voiceover, Diverse Voice Rotation & Zero-Drift Sound Design Guide

Audio-video sync and consistent vocal clarity are non-negotiable. Follow this **Zero-Drift + Consistent-Timbre Architecture** on every project.

## 1. Diverse Voice Rotation Roster (Never Reuse One Voice Every Time!)

Rotate narrator voices across projects to match each video's mood and genre (never default to `Orus` on every video):

| Voice | Character / Timbre | Best Genres |
| --- | --- | --- |
| **`Puck`** | Upbeat, crisp, energetic | Viral tech/AI tutorials, fast Reels, growth tips |
| **`Charon`** | Clear, authoritative, balanced | Explainers, documentaries, fact-driven stories |
| **`Fenrir`** | Bold, excitable, punchy | Sports highlights, hype hooks, big reveals |
| **`Kore`** | Firm, sharp, clean | Modern SaaS, agency reels, crisp breakdowns |
| **`Zephyr`** | Bright, agile, engaging | Fast-paced Shorts, youth/lifestyle, listicles |
| **`Aoede`** | Warm, natural storyteller | Mythology tales, emotional journeys, culture |
| **`Leda`** | Youthful, clear, expressive | Tutorials, Q&A, relatable creator reels |
| **`Orus`** | Grounded, dramatic | High-tension mysteries & dark-mode thrillers (use selectively) |

## 2. Fixing Mid-Video Deep / Boomy Voice Shifts (MANDATORY!)

A common failure in multi-beat TTS videos is the voice suddenly turning overly deep, muffled, or boomy in the middle of the video. Prevent this permanently with 3 strict rules:

1. **Lock ONE Vocal Style Prompt Per Video:** Use the **exact same `style` description** and the **exact same `voice`** across every beat of a single video. Never switch from *"deep ominous whisper"* on Beat 1 to *"energetic bright narrator"* on Beat 4 — that forces abrupt pitch/timbre jumps!
2. **Uniform Anti-Mud Broadcast EQ on EVERY Beat:** Process ALL beats through the **exact same FFmpeg vocal chain** (never apply heavy bass boost or muddy `aecho` reverb only on selected beats):
   ```bash
   ffmpeg -y -i raw_beat.wav -af "highpass=f=100,equalizer=f=220:t=q:w=1.2:g=-3.0,equalizer=f=3200:t=q:w=1.2:g=2.2,acompressor=threshold=-18dB:ratio=3:attack=10:release=120,loudnorm=I=-16:TP=-1.5:LRA=7" -ar 48000 -ac 1 clean_beat_48k.wav
   ```
   - `highpass=f=100` removes sub-100 Hz rumble/boominess.
   - `-3.0 dB` cut at `220 Hz` eliminates muddy "deep boxiness" so the voice stays crisp and natural from `0:00` to the final second.
   - Per-beat `loudnorm=I=-16` guarantees zero sudden volume or tonal dips between beats.
3. **Rule #2 Suspense Opening via Sound Design (Not Muddy Voice Reverb):**
   - Keep `0:00` free of full background music during the opening hook (`0–6 s` Shorts, `0–12 s` Long).
   - Build suspense with **clean, crisp voiceover** backed by sparse sound design (subtle clock tick, soft sub-drone, metallic chime, rising whoosh/riser) — then smoothly fade in **100% YouTube-policy-safe BGM** after the hook, ducked `-12 dB` under narration.

## 3. Zero-Drift Timing Architecture

1. **Atomic Beat-Level Audio-First Timing:**
   - Generate TTS in short `2–4 s` atomic beats (`beat_01.wav`, `beat_02.wav`, ...) and concatenate them programmatically while recording exact cumulative sample offsets into `timeline_events.json` (`0.000 s` precision).
   - For user-supplied clips, normalize VFR to strict CFR (`-fps_mode cfr -r 30`) with PTS reset first and extract exact `10 ms` speech onsets (`scripts/extract_word_beats.py` or `faster-whisper`).
2. **Single-Source-of-Truth `timeline_events.json` + Attack-Offset SFX Calibration:**
   - `click` / `pop` / `impact`: `attack_sec = 0.004` → place at `t_hit - 0.004 s`.
   - `whoosh` (`0.32 s`): `attack_sec = 0.160` → place at `t_cut - 0.160 s`.
   - `riser` (`0.50 s`): `attack_sec = 0.480` → place at `t_reveal - 0.480 s`.
3. **Final Mix & Mandatory Sync Gate:**
   - Master final stereo mix to `-14 LUFS` (`loudnorm=I=-14:TP=-1.5:LRA=11`, `48 kHz` stereo).
   - Reset PTS on final mux (`-vf setpts=PTS-STARTPTS -af asetpts=PTS-STARTPTS,aresample=async=1:first_pts=0 -fps_mode cfr -r 30 -movflags +faststart`) and pass `scripts/verify_av_sync.py` (`|v_start - a_start| <= 20 ms`, `|v_dur - a_dur| <= 40 ms`, strict CFR).
