import json, os, subprocess, sys
import numpy as np, soundfile as sf
import session, tr

data = session.build_all()          # {levels: [...], texts, poses, sk}
# Turkish fields
EN_TEXTS = json.load(open('texts_en.json'))
assert EN_TEXTS == data['texts'], 'cue texts changed: regenerate voices'
miss = [t for t in data['texts'] if tr.tr_text(t) is None]
assert not miss, miss
data['texts_tr'] = [tr.tr_text(t) for t in data['texts']]
missing = []
for lv in data['levels']:
    for s in lv['segments']:
        s['name_tr'] = tr.NAMES.get(s['name'], s['name'])
        s['short_tr'] = tr.NAMES.get(s['short'], s['name_tr'])
        s['tip_tr'] = tr.TIPS.get(s['tip'], s['tip'])
        s.pop('section', None)
        for k in ('name', 'short', 'name_tr', 'short_tr'):
            s[k] = s[k].replace(' × ', '\u00a0×\u00a0')
        missing += [x for x in (s['name'].replace('\u00a0', ' '),) if x not in tr.NAMES] + [s['tip']] * (s['tip'] not in tr.TIPS)
    for x in lv['sections']:
        x['name_tr'] = tr.SECTIONS.get(x['name'], x['name'])
if missing:
    print('missing TR:', sorted(set(missing)))

VOICES = [('neutral_a', 'Neutral A'), ('neutral_b', 'Neutral B'),
          ('neutral_c', 'Neutral C'), ('emma', 'Emma (female)')]
os.makedirs('app/voices', exist_ok=True)
import hashlib, glob
voices = []
GAP = 0.12
# one sprite per series, so a phone only downloads the voice for the class it plays
SER_TEXTS = {sr['id']: sorted({c['id'] for lv in data['levels'] if lv['series'] == sr['id'] for s in lv['segments'] for c in s['cues']})
             for sr in data['series']}
for vid, label in VOICES:
    d = f'clips/{vid}'
    files = [f'{d}/' + hashlib.md5(t.encode()).hexdigest()[:12] + '.wav' for t in data['texts']]
    if not all(os.path.exists(files[i]) for ids in SER_TEXTS.values() for i in ids):
        print('skip', vid); continue
    for old in glob.glob(f'app/voices/{vid}.*.mp3') + glob.glob(f'app/voices/{vid}-*.mp3'):
        os.remove(old)
    sprites = {}
    for ser, ids in SER_TEXTS.items():
        parts, offs, t, sr = [], [None] * len(data['texts']), 0.0, None
        for i in ids:
            x, sr = sf.read(files[i], dtype='float32')
            # trim leading/trailing near-silence
            nz = np.where(np.abs(x) > 0.004)[0]
            if len(nz): x = x[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
            offs[i] = [round(t, 3), round(len(x) / sr, 3)]
            parts.append(x); parts.append(np.zeros(int(GAP * sr), dtype='float32'))
            t += len(x) / sr + GAP
        tmp = f'app/voices/{vid}-{ser}'
        sf.write(tmp + '.wav', np.concatenate(parts), sr)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', tmp + '.wav', '-ac', '1', '-c:a', 'libmp3lame',
                        '-b:a', '48k', tmp + '.mp3'], check=True)
        os.remove(tmp + '.wav')
        # the file name carries a hash of its content, so the page can only ever load the sprite its offsets were made for
        # (an old cached or forgotten mp3 would otherwise play the wrong sentences)
        hsh = hashlib.md5(open(tmp + '.mp3', 'rb').read()).hexdigest()[:8]
        os.replace(tmp + '.mp3', f'{tmp}.{hsh}.mp3')
        sprites[ser] = dict(file=f'voices/{vid}-{ser}.{hsh}.mp3', offs=offs)
        print(vid, ser, 'audio', round(t), 's', os.path.getsize(f'{tmp}.{hsh}.mp3') // 1024, 'KB', hsh)
    voices.append(dict(id=vid, label=label, sprites=sprites))

# prune optional cues that would overlap, using the longest clip across voices (each level on its own timeline)
if voices:
    dmax = [max([sp['offs'][i][1] for v in voices for sp in v['sprites'].values() if sp['offs'][i]] or [0])
            for i in range(len(data['texts']))]
    for lv in data['levels']:
        dropped = 0
        segs = lv['segments']
        flat = []
        for si, s in enumerate(segs):
            for c in s['cues']:
                flat.append((s['start'] + c['t'], si, c))
        flat.sort(key=lambda x: x[0])
        last_end = -1
        keep = set()
        last_txt = {}
        for at, si, c in flat:
            d = dmax[c['id']]
            if c.get('opt') and at < last_end + 0.08:
                dropped += 1; continue
            if c.get('opt') and last_txt.get(si) == c['id']:
                dropped += 1; continue
            if c.get('opt') and at + d > segs[si]['start'] + segs[si]['dur'] - (2.95 if segs[si]['beeps'] else 0.2):
                dropped += 1; continue
            if not c.get('opt') and at < last_end - 0.05:
                print(f'MANDATORY OVERLAP [{lv["name"]}] {last_end - at:.2f}s [{segs[si]["name"]}] {c["text"][:50]}')
            keep.add(id(c)); last_end = max(last_end, at + d); last_txt[si] = c['id']
        for s in segs:
            s['cues'] = [c for c in s['cues'] if id(c) in keep]
        print(f"{lv['name']}: optional cues dropped {dropped}, kept {sum(len(s['cues']) for s in segs)}, {lv['total'] / 60:.1f} min")
for lv in data['levels']:
    for s in lv['segments']:
        for c in s['cues']:
            c.pop('text', None)
            if not c.get('opt'): c.pop('opt', None)

html = open('app_template.html').read()
html = html.replace('/*SESSION*/null', json.dumps(data, separators=(',', ':'), ensure_ascii=False))
html = html.replace('/*VOICES*/[]', json.dumps(voices, separators=(',', ':')))
open('app/index.html', 'w').write(html)
print('index.html', os.path.getsize('app/index.html') // 1024, 'KB; voices', [v['id'] for v in voices])
