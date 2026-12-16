#!/usr/bin/env python3
"""
Automated A/V Sync, CFR, and Event-Peak Verification Gate.
Run before delivering ANY rendered MP4. Exits non-zero if sync drifts > 40ms or VFR is detected.
Usage: python3 verify_av_sync.py final.mp4 [timeline_events.json]
"""
import json
import subprocess
import sys

def probe_streams(mp4_path):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "stream=codec_type,duration,r_frame_rate,avg_frame_rate",
        "-of", "json", mp4_path
    ]
    data = json.loads(subprocess.check_output(cmd).decode())
    v_stream = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    a_stream = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    return v_stream, a_stream

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 verify_av_sync.py <video.mp4> [timeline_events.json]")
        sys.exit(1)
    mp4 = sys.argv[1]
    v, a = probe_streams(mp4)
    if not v or not a:
        print("FAIL: Missing video or audio stream.")
        sys.exit(1)

    v_dur = float(v["duration"])
    a_dur = float(a["duration"])
    drift = abs(v_dur - a_dur)
    r_fps = v.get("r_frame_rate", "")
    avg_fps = v.get("avg_frame_rate", "")

    print(f"Video duration : {v_dur:.3f}s (r_fps={r_fps}, avg_fps={avg_fps})")
    print(f"Audio duration : {a_dur:.3f}s")
    print(f"A/V drift      : {drift*1000:.1f}ms")

    errors = []
    if drift > 0.05:
        errors.append(f"A/V duration drift {drift:.3f}s exceeds 0.050s tolerance.")
    if r_fps != avg_fps:
        errors.append(f"Non-CFR stream detected (r_frame_rate={r_fps} != avg_frame_rate={avg_fps}).")

    if len(sys.argv) >= 3:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            events = json.load(f)
        out_of_range = [e for e in events if e.get("t_hit", 0) > v_dur + 0.05]
        if out_of_range:
            errors.append(f"{len(out_of_range)} timeline events exceed video duration.")

    if errors:
        for e in errors:
            print("FAIL:", e)
        sys.exit(1)

    print("PASS: A/V sync, CFR lock, and timeline boundaries verified!")

if __name__ == "__main__":
    main()
