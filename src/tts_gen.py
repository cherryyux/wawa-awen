import json, os, sys, hashlib, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/tts/models/kokoro-v1.0.onnx", "/home/claude/tts/models/voices-v1.0.bin")
VOICES = {"neutral_a": ("bf_emma", "bm_fable", 0.5), "neutral_b": ("bf_isabella", "bm_daniel", 0.5),
          "neutral_c": ("bf_alice", "bm_lewis", 0.5), "emma": ("bf_emma", None, 1.0)}
texts = json.load(open(sys.argv[1]))
which = sys.argv[2:] or list(VOICES)
for v in which:
    f, m, w = VOICES[v]
    st = k.get_voice_style(f) * w + (k.get_voice_style(m) * (1 - w) if m else 0)
    os.makedirs(f"clips/{v}", exist_ok=True)
    for i, t in enumerate(texts):
        out = f"clips/{v}/{hashlib.md5(t.encode()).hexdigest()[:12]}.wav"
        if os.path.exists(out): continue
        s, sr = k.create(t, voice=st, speed=0.92, lang="en-gb")
        sf.write(out + ".tmp.wav", s, sr); os.rename(out + ".tmp.wav", out)
    print("done", v, flush=True)
