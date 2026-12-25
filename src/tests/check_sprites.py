"""Check every voice sprite: each cue's slice must match its own recording (catches a page/sprite mismatch)."""
import json, hashlib, subprocess, sys, numpy as np, soundfile as sf
html = open(sys.argv[1] if len(sys.argv) > 1 else 'app/index.html').read()
start = html.index('[{"id": "neutral_a"') if '[{"id": "neutral_a"' in html else html.index('[{"id":"neutral_a"')
depth = 0
for i, ch in enumerate(html[start:]):
    depth += ch == '['; depth -= ch == ']'
    if depth == 0: end = start + i + 1; break
voices = json.loads(html[start:end]); texts = json.load(open('texts_en.json'))
base = (sys.argv[2] if len(sys.argv) > 2 else 'app') + '/'
def env(x):
    n = len(x) // 240; return np.array([np.sqrt(np.mean(x[i*240:(i+1)*240]**2)) for i in range(n)])
ok = True
for v in voices:
  for ser, spr in v['sprites'].items():
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', base + spr['file'], '-ac', '1', '-ar', '24000', '/tmp/sprite.wav'], check=True)
    sp, sr = sf.read('/tmp/sprite.wav'); bad = []; n_ok = 0
    for i, t in enumerate(texts):
        if not spr['offs'][i]: continue
        off, dur = spr['offs'][i]
        seg = sp[int(off * sr):int((off + dur) * sr)]
        x, _ = sf.read(f"clips/{v['id']}/{hashlib.md5(t.encode()).hexdigest()[:12]}.wav", dtype='float32')
        nz = np.where(np.abs(x) > 0.004)[0]
        if len(nz): x = x[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        a, b = env(seg), env(x); n = min(len(a), len(b))
        if n < 5 or np.corrcoef(a[:n], b[:n])[0, 1] < .9: bad.append(t[:40])
        else: n_ok += 1
    print(v['id'], ser, 'clips', n_ok + len(bad), 'mismatched', len(bad), bad[:3]); ok &= not bad
sys.exit(0 if ok else 1)
