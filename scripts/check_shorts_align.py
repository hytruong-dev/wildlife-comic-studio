import json
from pathlib import Path
from faster_whisper import WhisperModel
import soundfile as sf
import numpy as np

p = Path("projects/mega-05-phong-cap-cuu-tao-hoa/audio/shorts.wav")
data, sr = sf.read(str(p), dtype="float32")
if data.ndim > 1:
    data = data.mean(axis=1)
if sr != 16000:
    idx = np.arange(0, len(data), sr / 16000.0)
    data = np.interp(idx, np.arange(len(data)), data).astype(np.float32)

model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=8)
segs, _ = model.transcribe(data, language="vi", word_timestamps=True)

for s in segs:
    print(f"[{s.start:5.2f} - {s.end:5.2f}] {s.text}")
    for w in s.words:
        if w.start >= 35.0:
            print(f"   {w.start:5.2f} - {w.end:5.2f}: {w.word}")

