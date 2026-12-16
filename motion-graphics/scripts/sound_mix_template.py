import numpy as np
import scipy.io.wavfile as wavfile
from scipy.signal import butter, lfilter
import subprocess
import os

SR = 44100
DURATION = 10.6  # 9.72s VO + clean ~0.88s CTA hold
N_SAMPLES = int(SR * DURATION)

def lowpass(data, cutoff, order=4):
    nyq = 0.5 * SR
    b, a = butter(order, cutoff / nyq, btype='low')
    return lfilter(b, a, data)

def highpass(data, cutoff, order=4):
    nyq = 0.5 * SR
    b, a = butter(order, cutoff / nyq, btype='high')
    return lfilter(b, a, data)

def make_sub_impact(dur=1.2, f_start=110.0, f_end=34.0, gain=0.85):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    freq = f_end + (f_start - f_end) * np.exp(-t * 10.0)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    sub = np.sin(phase) * np.exp(-t * 3.8)
    # punch transient
    click = np.random.randn(len(t)) * np.exp(-t * 60.0) * 0.4
    click = lowpass(click, 1800)
    out = (sub + click) * gain
    return out

def make_whoosh(dur=0.45, f_low=250.0, f_high=2400.0, gain=0.45):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    noise = np.random.randn(n)
    # swept bandpass feel via envelope + filtered noise
    env = np.sin(np.pi * (t / dur)) ** 1.6
    lp = lowpass(noise, f_high)
    hp = highpass(lp, f_low)
    # pitch-like tonal sweep
    sweep = np.sin(2 * np.pi * np.cumsum(np.linspace(180, 620, n)) / SR) * 0.15
    return (hp * 0.85 + sweep) * env * gain

def make_riser(dur=0.45, f_start=140.0, f_end=900.0, gain=0.35):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    freq = np.linspace(f_start, f_end, n)
    tone = np.sin(2 * np.pi * np.cumsum(freq) / SR)
    noise = highpass(lowpass(np.random.randn(n), 3500), 600) * 0.35
    env = (t / dur) ** 2.2
    return (tone * 0.6 + noise) * env * gain

def make_ui_pop(dur=0.09, freq=780.0, gain=0.35):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    f = freq * (1.0 + 0.5 * np.exp(-t * 50.0))
    sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45.0)
    return sig * gain

def make_glitch_zap(dur=0.28, gain=0.45):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    rng = np.random.default_rng(42)
    fm = np.sin(2 * np.pi * 120 * t + 12 * np.sin(2 * np.pi * 43 * t))
    crackle = rng.choice([-1.0, 0.0, 1.0], size=n, p=[0.1, 0.8, 0.1])
    env = np.exp(-t * 10.0)
    return lowpass(fm * 0.5 + crackle * 0.6, 4500) * env * gain

def make_ambient_bed(dur=DURATION):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    # Dark cinematic D-minor / D-sus2 pad (73.42 Hz, 110 Hz, 146.83 Hz, 164.81 Hz)
    pad = (
        0.40 * np.sin(2 * np.pi * 73.42 * t) +
        0.25 * np.sin(2 * np.pi * 110.00 * t + 0.3) +
        0.20 * np.sin(2 * np.pi * 146.83 * t + 0.7) +
        0.10 * np.sin(2 * np.pi * 164.81 * t + 1.1)
    )
    # subtle rhythmic pulse at 120 BPM (0.5s)
    pulse = 0.75 + 0.25 * np.sin(2 * np.pi * 2.0 * t)
    pad = lowpass(pad * pulse, 650)
    # fade in and fade out
    fade_in = np.minimum(1.0, t / 0.4)
    fade_out = np.minimum(1.0, (dur - t) / 0.8)
    return pad * fade_in * fade_out * 0.16

def add_at(mix, sig, time_sec):
    idx = int(time_sec * SR)
    if idx < 0 or idx >= len(mix):
        return
    end = min(len(mix), idx + len(sig))
    mix[idx:end] += sig[:end - idx]

def main():
    base = "artifacts/file_generation/ttl=63d/intermediate/mg_project"
    vo_sr, vo_raw = wavfile.read(f"{base}/assets/vo/vo_mono.wav")
    vo = vo_raw.astype(np.float32) / 32768.0
    if len(vo) < N_SAMPLES:
        vo = np.pad(vo, (0, N_SAMPLES - len(vo)))
    else:
        vo = vo[:N_SAMPLES]

    # Compute smooth VO envelope for sidechain ducking
    win = int(SR * 0.08)
    vo_abs = np.abs(vo)
    kernel = np.ones(win) / win
    vo_env = np.convolve(vo_abs, kernel, mode='same')
    duck = 1.0 - np.clip(vo_env * 8.0, 0.0, 0.65)

    bed = make_ambient_bed() * duck
    sfx = np.zeros(N_SAMPLES, dtype=np.float32)

    # Synced SFX events matching exact VO pauses & visual beats
    add_at(sfx, make_ui_pop(0.10, 880, 0.30), 0.02)          # Hook pop
    add_at(sfx, make_riser(0.42, 160, 850, 0.28), 0.93)       # Pause 1 riser
    add_at(sfx, make_whoosh(0.40, 220, 2600, 0.40), 1.25)     # Transition to Phone UI
    add_at(sfx, make_ui_pop(0.08, 1050, 0.22), 2.20)          # Waveform card lock
    add_at(sfx, make_ui_pop(0.08, 1200, 0.24), 3.55)          # AI Predict HUD pop
    add_at(sfx, make_whoosh(0.32, 300, 2200, 0.30), 3.60)
    add_at(sfx, make_glitch_zap(0.30, 0.42), 6.01)            # "Ye koi film nahi" glitch
    add_at(sfx, make_riser(0.42, 120, 720, 0.30), 7.50)       # Tension riser before reveal
    add_at(sfx, make_sub_impact(1.30, 115, 36, 0.78), 7.95)   # "AI ka asli sach hai" impact
    add_at(sfx, make_whoosh(0.45, 250, 2800, 0.32), 7.95)

    # Mix: VO prominent, bed & SFX balanced cleanly
    mix = vo * 0.95 + bed * 0.70 + sfx * 0.75
    # Soft clip safety
    mix = np.tanh(mix * 0.95)

    raw_mix_path = f"{base}/assets/sfx/mix_raw.wav"
    final_mix_path = f"{base}/assets/sfx/mix_loudnorm.wav"
    wavfile.write(raw_mix_path, SR, (mix * 32767).astype(np.int16))

    # Loudness normalize to -14 LUFS / -1.5 dBTP per SKILL.md §9
    cmd = [
        "ffmpeg", "-y", "-i", raw_mix_path,
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-ar", "48000", "-ac", "2", final_mix_path,
        "-loglevel", "error"
    ]
    subprocess.run(cmd, check=True)
    print("Audio mix & loudnorm (-14 LUFS) complete:", final_mix_path)

if __name__ == "__main__":
    main()
