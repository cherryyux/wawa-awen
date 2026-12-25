"""Extra voice coaching: breath with movement on every rep, breath reminders in holds, form tips."""

# rep: text for the move toward pose index i of the loop (None = silent)
# tips: form tips, breath: breath reminders for holds / fast loops
C = {
 'Malasana': dict(breath=['Inhale, lengthen your spine.', 'Exhale, sink a little deeper.']),
 'Wrists and ankles': dict(breath=['Inhale, slow circles.', 'Exhale, soften.']),
 'Breathe and roll the shoulders': dict(rep_parts={1: ['Exhale, roll forward and down.', 'Inhale, shoulders up.'], 2: ['Exhale, roll back and down.', 'Inhale, shoulders up.']}, breath=['Breathe in, slowly.', 'And breathe out.', 'Inhale, sit tall.', 'Exhale, soften your shoulders.']),
 'Cat–cow': dict(rep=['Inhale, cow. Belly drops, chest opens.', 'Exhale, round into cat. Chin to chest.'],
                 rep_short=['Inhale, cow.', 'Exhale, cat.'], every=0),
 'Bird dog': dict(rep=['Inhale, reach.', 'Exhale, centre.', 'Inhale, switch.', 'Exhale, centre.'], every=0,
                  tips=['Press the floor away with the standing hand.']),
 'Down dog, pedal the feet': dict(breath=['Inhale, lengthen your spine.', 'Exhale, press the heels toward the mat.', 'Spread your fingers wide.', 'Relax your neck.']),
 'Arm circles': dict(breath=['Breathe freely.', 'Shoulders relaxed, away from the ears.', 'Keep breathing.']),
 'Side bends': dict(rep=['Inhale, back to centre.', 'Exhale, bend to the side.', 'Inhale, centre.', 'Exhale, other side.']),
 'Slow sun salutation A': dict(breath=[]),
 'Low lunge': dict(breath=['Inhale, lift your chest.', 'Exhale, sink the hips a little lower.', 'Tailbone heavy, shoulders soft.', 'Breathe into the front of the hip.']),
 'Chair pulses': dict(breath=['Exhale up, inhale down.', 'Exhale as you rise.', 'Knees stay behind the toes.', 'Chest up, arms strong.', 'Keep breathing.']),
 'Mountain climbers': dict(breath=['Exhale as the knee comes in.', 'Breathe steadily.', 'Shoulders over wrists.', 'Core tight, hips level.', 'Quick feet, steady breath.']),
 'Lunge knee drive, side one': dict(rep=['Inhale, back.', 'Exhale, drive.'], tips=['Stand tall at the top.', 'Soft bend in the standing knee.']),
 'Lunge knee drive, side two': dict(rep=['Inhale, back.', 'Exhale, drive.'], tips=['Find your balance.', 'Strong core.']),
 'Chair to rise': dict(rep=['Exhale, sit.', 'Inhale, rise up.'], tips=['Squeeze your legs as you rise.', 'Find your balance on the toes.']),
 'Kneeling side kicks': dict(rep=['Inhale, back.', 'Exhale, kick.'],
                             tips=['Hips face forward.', 'Lift from the outer thigh.', 'Long, straight leg.']),
 'Hold and pulse': dict(breath=['Exhale, pulse up.', 'Breathe. Small pulses.', 'Toes pointed, hips steady.', 'Inhale. Exhale, keep pulsing.']),
 'Inner thigh lifts': dict(rep=['Inhale, lower.', 'Exhale, lift.'],
                           tips=['Flex the bottom foot.', 'Keep your body long.', 'Slow and controlled.']),
 'Inner thigh pulses': dict(breath=['Breathe out with every pulse.', 'Stay with it.']),
 'Dancer kicks': dict(rep=['Inhale, lower.', 'Exhale, kick up.'],
                      tips=['Control the way down.', 'Point through the toes.']),
 'Kick and tap': dict(rep=['Inhale, down.', 'Exhale, kick.', 'Tap.'], tips=['Squeeze the inner thighs.']),
 'Glute taps': dict(rep=['Inhale, tap.', 'Exhale, lift.'], tips=['Squeeze the glute at the top.', 'Keep the hips stacked.']),
 'Triceps push-ups': dict(rep=['Exhale, up.', 'Inhale, down.'], tips=['Elbows brush your ribs.']),
 'Plank and low hover': dict(breath=['Breathe.', 'Heels reach back.', 'Keep breathing.']),
 'Front, side, up, side': dict(rep=['Inhale, forward.', 'Exhale, side.', 'Inhale, up.', 'Exhale, side.'], tips=['Arms straight and strong.', 'Shoulders down.']),
 'Squeeze and reach': dict(rep=['Inhale, squeeze.', 'Exhale, reach.'], tips=['Shoulders down, chest open.']),
 'Cactus rotations': dict(rep=['Inhale, up.', 'Exhale, forward.'], tips=['Elbows stay level.', 'Slow and controlled.']),
 'Elbows in and open': dict(rep=['Inhale, open.', 'Exhale, close.'], tips=['Elbows stay high.']),
 'Elbow pulses': dict(breath=['Exhale, lift. Keep breathing.', 'Tiny lifts.', 'Shoulders away from the ears.']),
 'Arm circles#arms': dict(breath=['Breathe.', 'Small circles.']),
 'Pulse back': dict(breath=['Breathe.', 'Squeeze the shoulder blades.']),
 'Hold': dict(breath=['Breathe.', 'Keep the arms up.']),
 'Reverse table dips': dict(rep=['Exhale, press up.', 'Inhale, bend.'], tips=['Hips stay high.']),
 'Reverse table hold': dict(breath=['Inhale, lift the heart.', 'Exhale.']),
 'Boat pose': dict(breath=['Inhale, lift the chest.', 'Exhale, draw the belly in.', 'Long spine. Keep breathing.']),
 'Forearm plank': dict(breath=['Inhale.', 'Exhale, navel to spine.', 'Press the forearms into the mat.', 'Heels reach back.']),
 'Side plank, right': dict(breath=['Lift the hips.', 'Breathe.', 'Reach the top arm high.']),
 'Side plank, left': dict(breath=['Lift the hips.', 'Breathe.', 'Reach the top arm high.']),
 'Dead bug': dict(rep=['Inhale, back.', 'Exhale, extend.', 'Inhale, back.', 'Exhale, switch.'], tips=['Lower back stays down.']),
 'Plank to dolphin': dict(rep=['Inhale, plank.', 'Exhale, hips up.'], tips=['Press the forearms down.']),
 "Child's pose": dict(breath=['Breathe deeply.']),
 'Stand and breathe': dict(rep=['Inhale, arms up.', 'Exhale, arms down to tadasana.'], every=0),
 'Standing forward fold': dict(breath=['Breathe in deeply.', 'And let it go.', 'Heavier with every exhale.'], gap=12),
 'Cross-body stretch': dict(breath=['Breathe in. Exhale and relax.'], gap=11),
 'Triceps stretch': dict(breath=['Breathe in. Exhale, soften.'], gap=11),
 'Pigeon, side one': dict(breath=['Breathe into the hip.', 'Let it soften.', 'Slow, deep breaths.'], gap=12),
 'Pigeon, side two': dict(breath=['Breathe into the hip.', 'Let it soften.', 'Slow, deep breaths.'], gap=12),
 'Seated forward fold': dict(breath=['Inhale, lengthen.', 'Exhale, fold a little deeper.', 'Relax the neck.'], gap=12),
 'Supine twist': dict(breath=['Breathe into the side body.', 'Let the knees be heavy.', 'Slow exhale.'], gap=14),
 'Knees to chest': dict(breath=['Breathe.'], gap=14),
}

def est(text):
    return 0.052 * len(text) + 0.74

def enrich(seg):
    name = seg['name']
    key = name + '#arms' if name == 'Arm circles' and seg['section_name'] == 'Arms' else name
    spec = C.get(key)
    if not spec:
        return []
    dur = seg['dur']
    endlim = dur - (3.3 if seg['beeps'] else 0.8)
    taken = [(c['t'], c['t'] + est(c['text'])) for c in seg['cues']]
    first_free = max([b for a, b in taken] + [0])
    cand = []
    tips = list(spec.get('tips', []))
    for pi, p in enumerate(seg['parts']):
        t0 = p['t0']
        t1 = seg['parts'][pi + 1]['t0'] if pi + 1 < len(seg['parts']) else dur
        n = len(p['poses'])
        step = p['period'] / n if p['kind'] == 'loop' and n else 0
        rep = spec.get('rep_parts', {}).get(pi, spec.get('rep'))   # a loop can have its own rep cues
        if rep and p['kind'] == 'loop' and step >= 0.8 and len(rep) == n:
            k = 0
            # fast reps: one cue covers a whole out-and-back so the breath never skips a phase
            grp_n = 1 if step >= 2.2 else (n if n == 3 else 2)
            while True:
                t = t0 + k * step
                if t >= t1: break
                cyc = k // n
                tgt = (k + 1) % n
                if tips and cyc >= 3 and cyc % 3 == 0:
                    if k % n == 0: cand.append((t + 0.05, tips.pop(0)))
                elif k % grp_n == 0:
                    src = spec['rep_short'] if (cyc >= 3 and spec.get('rep_short')) else rep
                    txt = ' '.join(src[(tgt + j) % n] for j in range(grp_n))
                    cand.append((t + 0.05, txt, 'rep'))
                k += 1
        else:
            br = list(spec.get('breath', [])) + tips
            if not br: continue
            gap = spec.get('gap', 6)
            first_end = min([b for a, b in taken if a >= t0 - 0.5] + [t0])
            t = max(t0 + 2.5, first_end + 1.2)
            i = 0
            grp = ('g', pi)
            while t < t1 - 1.5:
                cand.append((t, br[i % len(br)], grp, br)); i += 1; t += gap
    # last-few nudge on longer working loops
    if seg['beeps'] and dur >= 30 and seg['section_name'] not in ('Warm-up', 'Cool-down'):
        cand.append((dur - 9.5, 'Last few. Keep breathing.'))
    out = []
    seq = {}
    for cd in sorted(cand, key=lambda x: x[0]):
        t, txt = cd[0], cd[1]
        is_rep = len(cd) == 3 and cd[2] == 'rep'
        if len(cd) > 3:  # breath list: keep the in/out order even when some slots are dropped
            grp, br = cd[2], cd[3]
            txt = br[seq.get(grp, 0) % len(br)]
        rep_like = is_rep or len(txt) < 26
        m = 0.12 if rep_like else 0.25
        for sh in ([0] if rep_like else [0, 1, 2, 3]):
            a, b = t + sh, t + sh + est(txt)
            if b > endlim: break
            if any(not (b + m <= x or a >= y + m) for x, y in taken): continue
            taken.append((a, b)); out.append(dict(t=round(a, 2), text=txt, opt=True))
            if len(cd) > 3: seq[cd[2]] = seq.get(cd[2], 0) + 1
            break
    return out
