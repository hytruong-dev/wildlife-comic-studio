"""
Tighten Shorts audio & timestamps (TASTE-81 / TASTE-82):
- Cuts leading silence (>0.06s) so voice hits IMMEDIATELY at frame 0-2 (no 0.6s dead air!)
- Compresses internal silence gaps (>0.26s) down to 0.14s with smooth 10ms crossfade
- Trims trailing silence so Shorts ends crisp and triggers instant Replay (APV > 90-100%)
- Remaps shorts_words.json and shorts_spec.json timestamps accurately.

Usage:
  python src/episode/tighten_shorts.py projects/<slug>
"""
import json
import shutil
import sys
from pathlib import Path
import numpy as np
import soundfile as sf


def tighten_project_shorts(proj: Path, max_gap: float = 0.24, keep_gap: float = 0.13, lead_keep: float = 0.05):
    wav_path = proj / "audio" / "shorts.wav"
    words_path = proj / "audio" / "shorts_words.json"
    spec_path = proj / "specs" / "shorts_spec.json"

    # Backup originals once
    bak_wav = proj / "audio" / "shorts_orig.wav"
    bak_words = proj / "audio" / "shorts_words_orig.json"
    bak_spec = proj / "specs" / "shorts_spec_orig.json"
    if not bak_wav.exists():
        shutil.copy2(wav_path, bak_wav)
    if not bak_words.exists():
        shutil.copy2(words_path, bak_words)
    if not bak_spec.exists():
        shutil.copy2(spec_path, bak_spec)

    # Always read from original backup so repeated runs are idempotent
    audio, sr = sf.read(bak_wav, dtype="float32")
    mono = audio.mean(axis=1) if audio.ndim == 2 else audio
    win = int(sr * 0.01)  # 10ms frames
    n_frames = len(mono) // win
    rms = np.sqrt(np.mean(mono[: n_frames * win].reshape(n_frames, win) ** 2, axis=1))
    thresh = max(0.008, float(np.percentile(rms, 90)) * 0.045)
    quiet = rms < thresh

    # Find contiguous quiet intervals (in seconds)
    padded = np.r_[False, quiet, False]
    edges = np.where(np.diff(padded.astype(int)) != 0)[0].reshape(-1, 2)
    gaps = [(a * 0.01, b * 0.01) for a, b in edges]

    cuts = []  # (cut_start_s, cut_end_s)
    total_dur = len(mono) / sr
    for l, r in gaps:
        dur = r - l
        if l <= 0.02:
            # Leading silence
            if dur > lead_keep + 0.03:
                cuts.append((0.0, r - lead_keep))
        elif r >= total_dur - 0.05:
            # Trailing silence
            if dur > 0.12:
                cuts.append((l + 0.08, total_dur))
        else:
            # Internal pause
            if dur > max_gap:
                # Cut from middle of pause, preserving keep_gap/2 on each side
                c0 = l + keep_gap * 0.5
                c1 = r - keep_gap * 0.5
                if c1 > c0 + 0.04:
                    cuts.append((c0, c1))

    # Build tightened audio with 10ms crossfades
    xfade = int(sr * 0.01)
    parts = []
    cur = 0
    for c0, c1 in cuts:
        i0 = max(cur, int(round(c0 * sr)))
        i1 = min(len(audio), int(round(c1 * sr)))
        if i0 > cur:
            seg = audio[cur:i0].copy()
            if len(seg) > xfade and i1 < len(audio):
                ramp = np.linspace(1.0, 0.0, xfade, dtype=np.float32)
                if seg.ndim == 2:
                    seg[-xfade:] *= ramp[:, None]
                else:
                    seg[-xfade:] *= ramp
            parts.append(seg)
        cur = i1
    if cur < len(audio):
        seg = audio[cur:].copy()
        if parts and len(seg) > xfade:
            ramp = np.linspace(0.0, 1.0, xfade, dtype=np.float32)
            if seg.ndim == 2:
                seg[:xfade] *= ramp[:, None]
            else:
                seg[:xfade] *= ramp
        parts.append(seg)

    out_audio = np.concatenate(parts, axis=0)
    new_dur = len(out_audio) / sr
    sf.write(wav_path, out_audio, sr)

    def remap_t(t: float) -> float:
        removed = 0.0
        for c0, c1 in cuts:
            if t >= c1:
                removed += (c1 - c0)
            elif t > c0:
                removed += (t - c0)
        return round(max(0.0, t - removed), 3)

    # Remap shorts_words.json
    words = json.loads(bak_words.read_text(encoding="utf-8"))
    for w in words:
        w["start"] = remap_t(float(w["start"]))
        w["end"] = max(w["start"] + 0.02, remap_t(float(w["end"])))
    words_path.write_text(json.dumps(words, ensure_ascii=False, indent=2), encoding="utf-8")

    # Remap shorts_spec.json
    spec = json.loads(bak_spec.read_text(encoding="utf-8"))
    spec["voice_end_s"] = round(new_dur, 2)
    spec["outro_buffer_s"] = 0.35
    spec["image_box"] = [800, 920]
    for i, b in enumerate(spec["beats"]):
        b["start_s"] = 0.0 if i == 0 else remap_t(float(b["start_s"]))
        b["draw_s"] = 0.28 if i == 0 else min(float(b.get("draw_s", 0.65)), 0.65)
        if i == 0:
            b["instant_hook"] = True
            b["start_progress"] = 0.85
        for st in b.get("stickers", []):
            st["t"] = remap_t(float(st["t"]))
        for cap in b.get("captions", []):
            cap["t"] = remap_t(float(cap["t"]))
        if "impacts" in b:
            b["impacts"] = [remap_t(float(x)) for x in b["impacts"]]
    spec["preview_times"] = [round(new_dur * f, 2) for f in [0.02, 0.15, 0.30, 0.45, 0.60, 0.75, 0.88, 0.96]]
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"TIGHTENED {proj.name}: {total_dur:.2f}s -> {new_dur:.2f}s ({len(cuts)} gaps cut, saved {total_dur - new_dur:.2f}s)")


if __name__ == "__main__":
    tighten_project_shorts(Path(sys.argv[1]))

