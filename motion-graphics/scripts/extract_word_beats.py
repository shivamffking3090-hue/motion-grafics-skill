#!/usr/bin/env python3
"""
Exact Audio-Locked Speech Onset & Pause Extractor (20ms precision).
Ensures scene cuts land on the EXACT start of spoken phrases — never early, never late.
Usage: python3 extract_word_beats.py input_audio.mp3
"""
import json
import subprocess
import sys
import tempfile
import os
import numpy as np
import scipy.io.wavfile as wavfile

def extract_speech_segments(audio_path, rms_thresh=0.025, min_pause_s=0.25):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name
    try:
        subprocess.run([
            "ffmpeg", "-y", "-i", audio_path, "-ar", "44100", "-ac", "1", wav_path, "-loglevel", "error"
        ], check=True)
        sr, data = wavfile.read(wav_path)
        x = data.astype(np.float32) / 32768.0
        duration = len(x) / float(sr)
        hop = int(sr * 0.02)
        rms = np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0, len(x)-hop, hop)])
        active = rms > rms_thresh

        raw_segs = []
        in_seg = False
        start = 0.0
        for i, a in enumerate(active):
            t = i * 0.02
            if a and not in_seg:
                start = t; in_seg = True
            elif not a and in_seg:
                if t - start >= 0.06:
                    raw_segs.append([round(start, 3), round(t, 3)])
                in_seg = False
        if in_seg:
            raw_segs.append([round(start, 3), round(duration, 3)])

        # Merge speech islands separated by less than min_pause_s into phrase beats
        phrases = []
        for s, e in raw_segs:
            if not phrases or (s - phrases[-1][1]) >= min_pause_s:
                phrases.append([s, e])
            else:
                phrases[-1][1] = e

        return {"duration": round(duration, 3), "phrase_beats": phrases, "speech_onsets": [p[0] for p in phrases]}
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 extract_word_beats.py <audio_file>")
        sys.exit(1)
    res = extract_speech_segments(sys.argv[1])
    print(json.dumps(res, indent=2))
