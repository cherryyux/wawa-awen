"""Session content: sections, segments, poses over time, voice cues. Exports session.json."""
import json
from poses import POSES, mirror, swap_legs, mod

# extra derived poses
X = dict(POSES)
X['downdog_pedal2'] = swap_legs(X['downdog_pedal'])
X['lowlunge_l'] = swap_legs(X['lowlunge'])
X['crescent_run_l'] = swap_legs(X['crescent_run'])
X['kneedrive_l'] = swap_legs(X['kneedrive'])
for n in ['kneel_side', 'kneel_kick', 'kneel_hold', 'kneel_hold_hi', 'lie_inner', 'lie_inner_up', 'lie_inner_hi',
          'lie_base', 'lie_kick', 'lie2_base', 'lie2_kick', 'lie2_tap', 'lie_glute_dn', 'lie_glute_up',
          'pigeon', 'pigeon_fold', 'downdog']:
    X[n + '_m'] = mirror(X[n])

SECTIONS = []
SEGS = []

def section(name):
    SECTIONS.append(dict(name=name, segs=[]))

def seg(name, dur, parts, cues, tip='', beeps=True, short=None):
    """parts: list of (t0, kind, poses, period, tr). cues: list of (t, text)."""
    s = dict(name=name, dur=dur, parts=[], cues=[dict(t=t, text=x) for t, x in cues], tip=tip,
             beeps=beeps, section=len(SECTIONS) - 1, short=short or name)
    for p in parts:
        t0, kind, poses = p[0], p[1], p[2]
        period = p[3] if len(p) > 3 else 0
        tr = p[4] if len(p) > 4 else 1.2
        if isinstance(poses, str):
            poses = [poses]
        for q in poses:
            assert q in X, q
        s['parts'].append(dict(t0=t0, kind=kind, poses=poses, period=period, tr=tr))
    SEGS.append(s)
    SECTIONS[-1]['segs'].append(len(SEGS) - 1)

def hold(t0, pose, tr=1.2):
    return (t0, 'hold', pose, 0, tr)

def loop(t0, poses, period, tr=1.2):
    return (t0, 'loop', poses, period, tr)

# ---- flows ----
SUN_A = [('arms_up', 'Inhale, sweep your arms up overhead.'), ('fold', 'Exhale, fold forward. Soft knees.'),
         ('halflift', 'Inhale, halfway lift. Long, flat back.'), ('plank', 'Exhale, step back to plank. Shoulders over wrists.'),
         ('plank', 'Inhale in plank. Long from head to heels.'),
         ('chaturanga', 'Exhale, lower halfway down. Elbows hug in.'), ('updog', 'Inhale, upward dog. Open your chest.'),
         ('downdog', 'Exhale, downward dog. Hips up and back.'), ('downdog', 'Inhale in downward dog. Lengthen your spine.'),
         ('fold', 'Exhale, step forward. Fold.'), ('halflift', 'Inhale, halfway lift. Long, flat back.'),
         ('fold', 'Exhale, fold. Let your head hang.'), ('arms_up', 'Inhale, rise all the way up. Arms overhead.'),
         ('mountain', 'Exhale, tadasana. Arms by your sides.')]
SUN_A_FAST = [('arms_up', 'Inhale, arms up.'), ('fold', 'Exhale, fold.'), ('halflift', 'Inhale, half lift.'),
              ('plank', 'Exhale, step back to plank.'), ('plank', 'Inhale, plank.'), ('chaturanga', 'Exhale, lower down.'),
              ('updog', 'Inhale, up dog.'), ('downdog', 'Exhale, down dog.'), ('downdog', 'Inhale, down dog.'),
              ('fold', 'Exhale, step forward.'), ('halflift', 'Inhale, half lift.'), ('fold', 'Exhale, fold.'),
              ('arms_up', 'Inhale, rise up.'), ('mountain', 'Exhale, tadasana.')]
VIN = [('plank', 'Exhale, step back to plank.'), ('plank', 'Inhale, plank.'), ('chaturanga', 'Exhale, lower down.'), ('updog', 'Inhale, up dog.'),
       ('downdog', 'Exhale, down dog.')]
SUN_B_FAST = ([('chair', 'Inhale, chair pose. Arms up.', 'Inhale, chair.'), ('fold', 'Exhale, fold.'), ('halflift', 'Inhale, half lift.')] + VIN +
              [('lunge_hands', 'Inhale, right foot between your hands.', 'Inhale, right foot forward.'),
               ('w1_prep', 'Exhale, ground the back heel. Square your hips.', 'Exhale, ground the back heel.'),
               ('warrior1', 'Inhale, rise up. Warrior one.', 'Inhale, warrior one.'),
               ('warrior1', 'Exhale, stay. Sink a little deeper.', 'Exhale, stay.'), ('warrior1', 'Inhale, reach up.')] + VIN +
              [('lunge_hands_l', 'Inhale, left foot between your hands.', 'Inhale, left foot forward.'),
               ('w1_prep_l', 'Exhale, ground the back heel. Square your hips.', 'Exhale, ground the back heel.'),
               ('warrior1_l', 'Inhale, rise up. Warrior one.', 'Inhale, warrior one.'),
               ('warrior1_l', 'Exhale, stay. Sink a little deeper.', 'Exhale, stay.'), ('warrior1_l', 'Inhale, reach up.')] + VIN +
              [('downdog', 'Inhale, down dog.'), ('fold', 'Exhale, step forward.'), ('halflift', 'Inhale, half lift.'),
               ('fold', 'Exhale, fold.'), ('chair', 'Inhale, chair pose.'),
               ('mountain', 'Exhale, tadasana.')])
ROUND = ['', 'Round two. ', 'Round three. ', 'Round four. ', 'Last round. ']

def flow(steps, rounds, step_durs, tr, lead=0.0, round_names=ROUND, alt=None):
    parts, cues, t = [], [], lead
    for r in range(rounds):
        for i, st in enumerate(alt if (alt and r % 2 == 0) else steps):
            pose, cue = st[0], st[1]
            if r > 0 and len(st) > 2: cue = st[2]
            d = step_durs[i] if isinstance(step_durs, list) else step_durs
            parts.append(hold(round(t, 3), pose, tr))
            cues.append((round(t + 0.15, 3), (round_names[r] if i == 0 and rounds > 1 else '') + cue))
            t += d
    return parts, cues, t

import sanskrit
LEVEL = 3          # 1 Beginner (Başlangıç), 2 Intermediate (Orta), 3 Advanced (İleri, the original series)
LEVELS = [(1, 'Beginner', 'Başlangıç'), (2, 'Intermediate', 'Orta'), (3, 'Advanced', 'İleri')]

def V(adv, mid, beg):
    """pick a value for the level being built"""
    return {3: adv, 2: mid, 1: beg}[LEVEL]

def cue2(t, dur):
    """a late cue moves earlier when a shorter level ends the segment sooner"""
    return min(t, dur - 9)

def rounds_named(n):
    return {5: ROUND, 3: ['', 'Round two. ', 'Last round. '], 2: ['', 'Last round. '], 1: ['']}[n]

# easier vinyasa: Intermediate lowers with knees down into cobra; Beginner also keeps the knees down in plank
_MID = {
    'Exhale, lower halfway down. Elbows hug in.': ('kp_down', 'Exhale, knees down, and lower halfway. Elbows hug in.'),
    'Exhale, lower down.': ('kp_down', 'Exhale, knees down, lower halfway.'),
    'Exhale, Chaturanga.': ('kp_down', 'Exhale, knees down, lower halfway.'),
    'Inhale, upward dog. Open your chest.': ('cobra', 'Inhale, cobra. Lift your chest, elbows hug in.'),
    'Inhale, up dog.': ('cobra', 'Inhale, cobra.'),
    'Inhale, Urdhva Mukha Svanasana.': ('cobra', 'Inhale, Bhujangasana.'),
}
_BEG = dict(_MID)
_BEG.update({
    'Exhale, step back to plank. Shoulders over wrists.': ('kp_up', 'Exhale, step back, and lower your knees. Shoulders over wrists.'),
    'Inhale in plank. Long from head to heels.': ('kp_up', 'Inhale, knee plank. Long from head to knees.'),
    'Exhale, step back to plank.': ('kp_up', 'Exhale, step back. Knees down.'),
    'Inhale, plank.': ('kp_up', 'Inhale, knee plank.'),
    'Exhale, step back. Phalakasana.': ('kp_up', 'Exhale, step back. Knees down.'),
    'Inhale, Phalakasana.': ('kp_up', 'Inhale, knee plank.'),
    'Exhale, lower halfway down. Elbows hug in.': ('kp_down', 'Exhale, lower halfway. Elbows hug in.'),
    'Exhale, lower down.': ('kp_down', 'Exhale, lower halfway.'),
    'Exhale, Chaturanga.': ('kp_down', 'Exhale, lower halfway.'),
})

def ease(steps):
    m = {3: {}, 2: _MID, 1: _BEG}[LEVEL]
    return [m[st[1]] if st[1] in m else st for st in steps]

def make(level):
    """build the whole Full Body Flow series for one level into SECTIONS / SEGS"""
    global LEVEL
    LEVEL = level
    SECTIONS.clear(); SEGS.clear()
    section('Warm-up')
    seg('Welcome', 16, [hold(0, 'stand_front', 0.1)],
        [(0.6, 'Welcome to your full body flow. We start standing, and loosen up the whole body. '
               'Then yoga cardio, legs, arms, core, and a long cool-down. Grab your mat and some water.')],
        tip=V('Mat, water, and about eighty minutes.', 'Mat, water, and about seventy minutes.', 'Mat, water, and about an hour.'),
        beeps=False)

    # ================= WARM-UP =================
    # qi gong loosening, standing, the same in every level; ends in Malasana
    seg('Shaking', 60, [hold(0, 'qg_soft', 1.2), loop(2, ['qg_soft', 'qg_bounce'], 0.5, 0.2)],
        [(0.4, 'Stand with your feet hip-width apart, knees soft. Start to bounce gently, and let the whole body shake.'),
         (20, 'Let the arms and shoulders go loose. Shake out the hands.'),
         (40, 'Breathe out through the mouth. Let it all go.')],
        tip='Knees soft. Let everything jiggle.', beeps=False)
    seg('Tapping', 75,
        [loop(0, ['qg_tap_a', 'qg_tap_a2'], 0.5, 0.4), loop(15, ['qg_tap_b', 'qg_tap_b2'], 0.5, 0.6),
         loop(30, ['qg_hips', 'qg_hips2'], 0.5, 0.6), hold(45, 'halflift', 1.8), loop(48, ['halflift', 'fold'], 3.0, 1.0),
         hold(66, 'stand_front', 4.0)],
        [(0.4, 'Now tap the body awake. Loose fists or open palms. Tap down the outside of one arm, and up the inside.'),
         (15, 'Other arm.'), (30, 'Tap your lower back, around the kidneys.'),
         (45, 'Fold forward, and tap down the outside of the legs, and up the inside.'),
         (66, 'Slowly roll up to standing.')],
        tip='Arms, lower back, legs.', beeps=False)
    seg('Swinging arms', 60, [hold(0, 'stand_front', 1.0), loop(2, ['qg_swing_r', 'qg_swing_l'], 2.4, 1.0)],
        [(0.4, 'Let the arms swing. Turn from the waist, side to side, and let the arms wrap around you.'),
         (30, 'Let the head and eyes follow. Breathe easy.')],
        tip='Turn from the waist. Arms loose.', beeps=False)
    QW = ['qg_wr_up', 'qg_wr_out', 'qg_wr_down', 'qg_wr_in']
    seg('Joint circles', 100,
        [loop(0, ['stand_front', 'qg_neck_r', 'stand_front', 'qg_neck_l'], 7, 1.2), loop(16, ['stand_front', 'qg_sh_up'], 3, 0.9),
         loop(32, QW, 3.2, 0.6), loop(48, ['qg_hipc', 'qg_hip_r', 'qg_hipc', 'qg_hip_l'], 4, 1.0),
         loop(64, ['qg_knees', 'qg_knees2'], 3, 1.2), loop(80, ['qg_ankle', 'qg_ankle2', 'qg_ankle', 'qg_ankle3'], 3.2, 1.0),
         loop(90, ['qg_ankle_l', 'qg_ankle2_l', 'qg_ankle_l', 'qg_ankle3_l'], 3.2, 1.2)],
        [(0.4, 'Now circle the joints, top to bottom. Start with the neck. Slow half circles, ear to shoulder.'),
         (16, 'Shoulders. Roll them up, back and down.'), (32, 'Wrists. Arms forward, and circle the hands.'),
         (48, 'Hands on your hips. Big hip circles.'), (64, 'Hands on your knees. Circle the knees.'),
         (80, 'Lift one foot, and circle the ankle.'), (90, 'Other foot.')],
        tip='Neck, shoulders, wrists, hips, knees, ankles.', beeps=False)
    seg('Malasana', 45, [hold(0, 'malasana', 3.0)],
        [(0.4, 'Feet wide, toes out. Sink down into a deep squat, Malasana. Palms together, elbows press into the knees.'),
         (25, 'Long spine. Breathe into the hips.')],
        tip='Heels down if you can. Long spine.')
    seg('Cat–cow', V(60, 60, 45), [hold(0, 'table', 1.6), loop(4, ['cow', 'cat'], 8, 1.6)],
        [(0.4, 'Come onto all fours. Wrists under shoulders, knees under hips.')],
        tip='Inhale: belly down, gaze up. Exhale: round the back.')
    seg('Bird dog', V(60, 60, 45), [hold(0, 'table', 1.0), loop(3, ['birddog', 'table', 'birddog2', 'table'], 9, 1.2)],
        [(0.4, 'Reach one arm forward and the opposite leg back. Then switch sides. Slow and steady.')],
        tip='Opposite arm and leg. Hips stay level.')
    seg('Down dog, pedal the feet', V(60, 60, 45),
        [hold(0, 'downdog', 1.8), loop(6, ['downdog', 'downdog_pedal', 'downdog', 'downdog_pedal2'], 4, 1.0)],
        [(0.4, 'Tuck your toes and lift your hips into downward dog.'),
         (6, 'Pedal out your feet. Bend one knee, then the other.'),
         (36, 'Let your head hang. Breathe into the backs of your legs.')],
        tip='Bend one knee, then the other.')
    seg('Roll up', 12, [hold(0, 'fold', 1.6), hold(5, 'mountain', 3.0)],
        [(0.4, 'Walk your hands back to your feet, and slowly roll up to standing.')],
        tip='Slowly, one vertebra at a time.', beeps=False)
    seg('Side bends', V(60, 60, 45),
        [hold(0, 'stand_up', 1.2), loop(4.2, ['stand_up', 'sidebend_l', 'stand_up', 'sidebend_r'], 10, 1.0)],
        [(0.4, 'Reach both arms up. Exhale, and bend to one side.')],
        tip='Arms up. Bend side to side with the breath.')
    n = V(3, 2, 2)
    p, c, t = flow(ease(SUN_A), n, [5, 5, 4, 5, 4, 4, 5, 5, 5, 5, 4, 5, 5, 5], 1.6, round_names=V(ROUND, rounds_named(n), rounds_named(n)))
    seg('Slow sun salutation A', round(t), p, c, beeps=False,
        tip=V('Three slow rounds. One breath per movement.', 'Two slow rounds. One breath per movement.', 'Two slow rounds. One breath per movement.'))
    d = V(60, 60, 50)
    seg('Low lunge', d, [hold(0, 'lowlunge', 2.0), hold(d / 2, 'lowlunge_l', 2.4)],
        [(0.4, 'Step one foot back and lower the knee into a low lunge. Arms up, sink the hips.'),
         (d / 2, 'Switch sides.')],
        tip='Front knee over ankle. Arms reach up.')

    # ================= YOGA CARDIO =================
    section('Yoga cardio')
    seg('Get ready', 15, [hold(0, 'mountain', 2.0)],
        [(0.4, 'Now we raise the heart rate. One breath per movement. Stay light on your feet, and keep breathing.')],
        tip='Keep moving. Breathe through the nose if you can.', beeps=False)
    n, pace = V(5, 3, 2), V(3, 3, 4)
    p, c, t = flow(ease(SUN_A_FAST), n, pace, 1.0, alt=ease(sanskrit.SUN_A_FAST_SK), round_names=rounds_named(n))
    seg(f'Sun salutation A × {n}', round(t), p, c, tip='One breath, one movement. Keep the pace.', beeps=False, short=f'Sun A × {n}')
    seg('Shake it out', 15, [loop(0, ['stand_out_lo', 'stand_front'], 0.7, 1.0)],
        [(0.4, 'Nice. Shake out your arms. Sun salutation B is next.')], tip='Shake out the arms and legs.')
    p, c, t = flow(ease(SUN_B_FAST), n, pace, 1.0, alt=ease(sanskrit.SUN_B_FAST_SK), round_names=rounds_named(n))
    seg(f'Sun salutation B × {n}', round(t), p, c, tip='Chair, warrior one each side. Keep it flowing.', beeps=False, short=f'Sun B × {n}')
    seg('Shake it out', 15, [loop(0, ['stand_out_lo', 'stand_front'], 0.7, 1.0)],
        [(0.9, V('Shake it out. Three rounds of a cardio circuit are next. Forty-five seconds each.',
                 'Shake it out. Two rounds of a cardio circuit are next. Forty seconds each.',
                 'Shake it out. One round of a cardio circuit is next. Thirty seconds each.'))],
        tip=V('Circuit next: 3 rounds, 45 seconds each.', 'Circuit next: 2 rounds, 40 seconds each.', 'Circuit next: 1 round, 30 seconds each.'))
    nr, d = V(3, 2, 1), V(45, 40, 30)
    for r in range(nr):
        pre = {3: ['Round one. ', 'Round two. ', 'Last round. '], 2: ['Round one. ', 'Last round. '], 1: ['']}[nr][r]
        seg('Chair pulses', d, [hold(0, 'chair', 1.4), loop(2, ['chair', 'chair_low'], V(1.4, 1.4, 2.0), 0.8)],
            [(0.3, pre + 'Chair pose pulses. Sit low, and pulse up and down. Weight in your heels.'),
             (V(25, 22, 17), 'Stay low. Keep the chest lifted.')],
            tip='Sit low, pulse. Weight in the heels.')
        seg('Mountain climbers', d, [hold(0, 'plank', 1.6), loop(3, ['mclimb1', 'plank', 'mclimb2', 'plank'], V(1.4, 1.8, 2.8), 0.8)],
            [(0.3, V('Hands down, step back to plank. Mountain climbers. Drive one knee in, then the other.',
                     'Hands down, step back to plank. Mountain climbers. Drive one knee in, then the other.',
                     'Hands down, step back to plank. Step one knee in, then the other. Slow and steady.')),
             (V(25, 22, 17), 'Hips low. Find your rhythm.')],
            tip='Knee to chest, switch. Hips low.')
        seg('Lunge knee drive, side one', d,
            [hold(0, 'crescent_run', 2.0), loop(3, ['crescent_run', 'kneedrive'], V(3.2, 3.2, 4.0), 0.9)],
            [(0.3, 'Stand up and step one foot back into a high lunge. Drive the back knee up as you rise, then step it back.'),
             (V(28, 24, 18), 'Use your arms. Keep going.')],
            tip='Back knee drives up, step back.')
        seg('Lunge knee drive, side two', d,
            [hold(0, 'crescent_run_l', 1.6), loop(3, ['crescent_run_l', 'kneedrive_l'], V(3.2, 3.2, 4.0), 0.9)],
            [(0.3, 'Switch sides. Other leg steps back, and drive the knee up.'),
             (V(28, 24, 18), 'Strong standing leg.')],
            tip='Same on the other side.')
        seg('Chair to rise', d, [hold(0, 'chair', 1.4), loop(2, ['chair', 'rise_toes'], V(3.0, 3.0, 3.6), 0.8)],
            [(0.3, 'Chair to rise. Sit back into chair, then rise all the way up onto your toes, arms reaching high.'),
             (V(25, 22, 17), 'Last push. You\'ve got this.' if r == nr - 1 else 'Heels lift high. Keep breathing.')],
            tip='Sit low, then rise onto your toes, arms up.')

    # ================= LEGS =================
    section('Legs')
    def leg_side(m, first):
        sfx = '_m' if m else ''
        side = 'side one' if first else 'side two'
        d = 50
        seg('Kneeling side kicks', d,
            [hold(0, 'kneel_side' + sfx, 2.2), loop(5, ['kneel_side' + sfx, 'kneel_kick' + sfx], 3.2, 1.3)],
            [(0.3, ('Come up to your knees and extend one leg out to the side. Arms open.' if first else
                    'Other side. Extend the other leg out to the side. Arms open.')),
             (6, 'Place one hand down and kick the straight leg up. Then come back to centre.'),
             (cue2(32, d), 'Point your toes. Keep your core strong.')],
            tip='Hand down, kick the straight leg up, back to centre.', short='Side kicks, ' + side)
        d = 40
        seg('Hold and pulse', d,
            [hold(0, 'kneel_hold' + sfx, 1.4), loop(10, ['kneel_hold' + sfx, 'kneel_hold_hi' + sfx], 0.8, 0.6)],
            [(0.3, 'Kick it up and hold it there. Hand to your waist. Don\'t let the leg drop.'),
             (10, 'Now pulse it up. Small and controlled.')],
            tip='Leg stays up. Tiny pulses.')
        d = 45
        seg('Inner thigh lifts', d,
            [hold(0, 'lie_inner' + sfx, 2.6), loop(5, ['lie_inner' + sfx, 'lie_inner_up' + sfx], 3.2, 1.0)],
            [(0.3, 'Lie down on your side, head resting on your bottom arm. Bend the top knee and place that foot in front.'),
             (6.6, 'Lift the bottom leg, and lower. It is not about height. Feel the inner thigh.')],
            tip='Bottom leg lifts. Height doesn\'t matter.')
        d = 30
        seg('Inner thigh pulses', d,
            [hold(0, 'lie_inner_up' + sfx, 1.0), loop(6, ['lie_inner_up' + sfx, 'lie_inner_hi' + sfx], 0.8, 0.5)],
            [(0.3, 'Hold the leg up. Breathe.'), (6, 'Now tiny pulses.')],
            tip='Hold, then tiny pulses.')
        d = 45
        seg('Dancer kicks', d,
            [hold(0, 'lie_base' + sfx, 1.6), loop(4, ['lie_base' + sfx, 'lie_kick' + sfx], 3.4, 1.0)],
            [(0.3, 'Extend the top leg long. Kick it up high, then lower it slowly, with control.'),
             (cue2(25, d), 'Like a ballet dancer. Long, pointed leg.')],
            tip='Kick up, lower slowly with control.')
        d = 50
        seg('Kick and tap', d,
            [hold(0, 'lie2_base' + sfx, 1.6), loop(4, ['lie2_base' + sfx, 'lie2_kick' + sfx, 'lie2_tap' + sfx], 4.8, 0.9)],
            [(0.3, 'Head rests on your bottom arm. Kick the top leg up, stop, then lift the bottom leg to tap the feet together.'),
             (cue2(30, d), 'Inner and outer thighs. Keep breathing.')],
            tip='Kick, stop, lift the bottom leg to tap.')
        d = 50
        seg('Glute taps', d,
            [hold(0, 'lie_glute_dn' + sfx, 1.6), loop(4, ['lie_glute_dn' + sfx, 'lie_glute_up' + sfx], 3.0, 0.9)],
            [(0.3, 'Bend the bottom knee and bring the top leg forward. Top arm reaches up. Tap your toes down, and lift.'),
             (cue2(30, d), 'Full body engaged. Never hold your breath.')],
            tip='Top leg forward. Tap the toes, lift.')
    leg_side(False, True)
    seg('Switch sides', 10, [hold(0, 'kneel_side_m', 2.5)],
        [(0.3, 'Come back up to your knees. Let\'s do the other side.')], tip='Other side next.', beeps=False)
    leg_side(True, False)

    # ================= ARMS =================
    section('Arms')
    d = 40
    seg('Triceps push-ups', d, [hold(0, 'kp_up', 2.4), loop(4, ['kp_up', 'kp_down'], 3.4, 1.2)],
        [(0.3, 'Come into a knee plank. Elbows hug in and point back. Lower down, press up.'),
         (cue2(24, d), 'Triceps, not chest. Keep going.')],
        tip='Knees down. Elbows hug in, point back.')
    # Advanced holds a full plank and chaturanga; Intermediate hovers with the knees down; Beginner stays on the knees
    pl, hv = V('plank', 'plank', 'kp_up'), V('chaturanga', 'kp_down', 'kp_down')
    t1, t2 = round(d * .25), round(d * .65)
    seg('Plank and low hover', d, [hold(0, pl, 1.4), hold(t1, hv, 1.6), hold(t2, pl, 1.4)],
        [(0.3, V('Tuck your toes into plank. Navel in.', 'Tuck your toes into plank. Navel in.', 'Come into a knee plank. Navel in.')),
         (t1, V('Lower halfway and hover. Elbows over wrists. Hold.', 'Knees down, lower halfway and hover. Elbows over wrists. Hold.',
                'Lower halfway and hover. Elbows over wrists. Hold.')),
         (t2, V('Press back up to plank. Breathe.', 'Press back up to plank. Breathe.', 'Press back up. Breathe.'))],
        tip='Plank, hover halfway, back to plank.')
    seg('Triceps push-ups', 40, [hold(0, 'kp_up', 1.4), loop(3, ['kp_up', 'kp_down'], 3.4, 1.2)],
        [(0.3, 'Knees down, another set. Stay in full plank if you feel strong.')],
        tip='Option: full plank.')
    if LEVEL == 3:
        seg('Hover, up dog, child\'s pose', 30,
            [hold(0, 'plank', 1.4), hold(3, 'chaturanga', 1.6), hold(16, 'updog', 1.6), hold(22, 'child', 2.2)],
            [(0.3, 'Tuck the toes, and lower to a hover. Hold.'), (16, 'Release into upward dog.'),
             (22, 'And sit back into child\'s pose.')],
            tip='Hover, up dog, rest.', short='Hover to child\'s pose')
    else:
        seg('Hover, cobra, child\'s pose', 30,
            [hold(0, pl, 1.4), hold(3, 'kp_down', 1.6), hold(16, 'cobra', 1.6), hold(22, 'child', 2.2)],
            [(0.3, V('', 'Knees down, and lower to a hover. Hold.', 'Lower to a hover. Hold.')), (16, 'Release into cobra.'),
             (22, 'And sit back into child\'s pose.')],
            tip='Hover, cobra, rest.', short='Hover to child\'s pose')
    d = 45
    seg('Front, side, up, side', d,
        [hold(0, 'seat', 2.6), loop(5, ['seat_front', 'seat_out', 'seat_up', 'seat_out'], 6.4, 0.9)],
        [(0.3, 'Come to a comfortable seat. Arms long. Forward, side, up, side.'),
         (cue2(24, d), 'Shoulders down, arms strong. It burns soon. Stay with it.')],
        tip='Straight, strong arms. Shoulders down.')
    d = 30
    seg('Squeeze and reach', d, [loop(0, ['seat_squeeze', 'seat_front'], 3.4, 0.9)],
        [(0.3, 'Bend the elbows, squeeze your shoulder blades together, then reach forward.')],
        tip='Squeeze the shoulder blades, reach.')
    seg('Cactus rotations', d, [hold(0, 'seat_cactus', 1.2), loop(2, ['seat_cactus', 'seat_cactus_fwd'], 3.2, 0.8)],
        [(0.3, 'Elbows at shoulder height, bent to ninety degrees. Rotate the forearms forward, and back up.')],
        tip='Elbows stay level. Only the forearms move.')
    seg('Elbows in and open', d, [loop(0, ['seat_cactus', 'seat_elbows_in'], 3.2, 0.8)],
        [(0.3, 'Bring the elbows together in front of your face, then open wide.')],
        tip='Elbows stay at shoulder height.')
    d = 50
    seg('Elbow pulses', d,
        [loop(0, ['seat_cactus', 'seat_cactus_hi'], 0.6, 0.6), loop(d / 2, ['seat_elbows_in', 'seat_elbows_in_hi'], 0.6, 0.8)],
        [(0.3, 'Elbows wide, and pulse them up. Tiny lifts.'), (d / 2, 'Now elbows together, and keep pulsing up.')],
        tip='Tiny lifts. Shoulders away from ears.')
    d = 40
    seg('Arm circles', d, [loop(0, ['seat_out_hi', 'seat_out', 'seat_out_lo', 'seat_out'], 0.9, 0.9)],
        [(0.3, 'Arms out to the sides. Small circles forward.'), (d / 2, 'And reverse.')],
        tip='Small circles. Neck long.')
    seg('Pulse back', 20, [loop(0, ['seat_out', 'seat_out_lo'], 0.7, 0.6)],
        [(0.3, 'Open the palms and pulse the arms back. Squeeze the shoulder blades.')],
        tip='Arms stay at shoulder height.')
    d = 20
    seg('Hold', d, [hold(0, 'seat_out', 0.6)],
        [(0.3, 'Palms down. Just hold. Don\'t let the arms drop.'), (d - 3, 'And release.')],
        tip='Don\'t let the arms drop.')
    d = 45
    seg('Reverse table dips', d, [hold(0, 'revtable', 2.4), loop(5, ['revtable', 'revtable_dip'], 3.4, 1.2)],
        [(0.3, 'Feet flat, hands behind you, fingers toward your feet. Lift your hips. Bend the elbows, and press back up.'),
         (cue2(28, d), 'Hips stay high. Last few.')],
        tip='Hips high. Bend and straighten the elbows.')
    seg('Reverse table hold', 15, [hold(0, 'revtable_open', 1.4)],
        [(0.3, 'Lift the hips high and let your head drop back. Breathe.')], tip='Open the chest. Breathe.')

    # ================= CORE =================
    section('Core')
    nr = V(2, 2, 1)
    for r in range(nr):
        pre = ['Round one. ', 'Round two. '][r] if nr > 1 else ''
        d = V(40, 30, 30)
        seg('Boat pose', d, [hold(0, V('boat', 'boat', 'boat_knees'), 2.4)],
            [(0.3, pre + V('Sit down, lean back, and lift your legs into boat pose. Long spine, arms reach forward.',
                           'Sit down, lean back, and lift your legs into boat pose. Long spine, arms reach forward.',
                           'Sit down, lean back, and lift your feet. Knees bent, shins parallel to the floor. Arms reach forward.')),
             (cue2(24, d), V('Bend the knees if you need to.', 'Bend the knees if you need to.', 'Long spine. Breathe.'))],
            tip=V('Long spine. Bend the knees if needed.', 'Long spine. Bend the knees if needed.', 'Knees bent, long spine.'))
        d = V(50, 40, 30)
        seg('Forearm plank', d, [hold(0, V('fplank', 'fplank', 'fplank_knee'), 2.4)],
            [(0.3, V('Come onto your forearms into a plank. Draw the navel to the spine with every exhale.',
                     'Come onto your forearms into a plank. Draw the navel to the spine with every exhale.',
                     'Come onto your forearms, knees down. Draw the navel to the spine with every exhale.')),
             (cue2(30, d), 'Hold it. Breathe.')], tip='Navel to spine on every exhale.')
        d = V(35, 25, 25)
        seg('Side plank, right', d, [hold(0, V('sideplank', 'sideplank', 'sideplank_knee'), 1.8)],
            [(0.3, V('Roll onto one hand for side plank. Stack your feet and lift the top arm.',
                     'Roll onto one hand for side plank. Stack your feet and lift the top arm.',
                     'Roll onto one hand for side plank, bottom knee down. Lift the top arm.'))],
            tip=V('Hips high. Option: bottom knee down.', 'Hips high. Option: bottom knee down.', 'Hips high. Bottom knee stays down.'),
            short='Side plank R')
        seg('Side plank, left', d, [hold(0, V('sideplank_l', 'sideplank_l', 'sideplank_knee_l'), 1.8)],
            [(0.3, 'Other side.')], tip='Hips high.', short='Side plank L')
        d = V(50, 40, 40)
        seg('Dead bug', d, [hold(0, 'deadbug', 2.4), loop(5, ['deadbug', 'deadbug_a', 'deadbug', 'deadbug_b'], 6.8, 1.3)],
            [(0.3, 'Lie on your back. Arms up, knees over hips. Lower the opposite arm and leg, then switch.'),
             (cue2(30, d), 'Keep your lower back on the mat.')], tip='Lower back stays on the mat.')
        d, fp = V(50, 40, 30), V('fplank', 'fplank', 'fplank_knee')
        seg('Plank to dolphin', d, [hold(0, fp, 2.4), loop(4, [fp, 'dolphin'], 3.6, 1.4)],
            [(0.3, V('Forearm plank. Lift your hips up into dolphin, then lower back to plank.',
                     'Forearm plank. Lift your hips up into dolphin, then lower back to plank.',
                     'Forearms down, knees down. Lift your hips up into dolphin, then lower back down.')),
             (cue2(32, d), 'Last one. Strong finish.' if (nr > 1 and r == nr - 1) else 'Shoulders over elbows.')][:V(2, 2, 1)],
            tip='Hips up, then back to plank.')   # Beginner's 30 s set is all breath cues
        if r < nr - 1:
            seg('Child\'s pose', 20, [hold(0, 'child', 2.2)],
                [(0.3, 'Rest in child\'s pose. One more round.')], tip='Rest. One more round.', beeps=False)

    # ================= COOL-DOWN =================
    section('Cool-down')
    seg('Stand and breathe', 60, [hold(0, 'mountain', 3.0), loop(6, ['arms_up', 'mountain'], 10, 4.0)],
        [(0.4, 'Come up to standing, and slow everything down.'),
         (6, 'Inhale, arms up. Exhale, arms down by your sides.')], tip='Let the heart rate come down.', beeps=False)
    seg('Standing forward fold', 60, [hold(0, 'fold', 3.0)],
        [(0.4, 'Fold forward. Bend the knees as much as you like, and let your head hang heavy.')],
        tip='Soft knees. Heavy head.', beeps=False)
    d = 60
    seg('Cross-body stretch', d, [hold(0, 'crossbody', 3.0), hold(d / 2, 'crossbody_l', 2.0)],
        [(0.4, 'Roll up slowly. Bring one arm across your chest and hug it in.'), (d / 2, 'Switch arms.')],
        tip='Shoulder down, hug the arm in.', beeps=False)
    seg('Triceps stretch', d, [hold(0, 'triceps', 2.0), hold(d / 2, 'triceps_l', 2.0)],
        [(0.4, 'Reach one arm up, bend the elbow, and drop the hand behind your head. Gently press the elbow.'),
         (d / 2, 'Other side.')], tip='Gentle pressure on the elbow.', beeps=False)
    d, tf = 70, 35
    seg('Pigeon, side one', d, [hold(0, 'downdog', 3.0), hold(8, 'pigeon', 2.5), hold(tf, 'pigeon_fold', 3.0)],
        [(0.4, 'Come down to all fours, and lift into downward dog.'),
         (8, 'Bring one knee forward behind your wrist, and lay the back leg long. Keep the front foot flexed.'),
         (tf, 'If it feels good, walk your hands forward and fold.')], tip='Front foot flexed. Hips square.', beeps=False)
    seg('Pigeon, side two', d, [hold(0, 'downdog_m', 2.0), hold(8, 'pigeon_m', 2.5), hold(tf, 'pigeon_fold_m', 3.0)],
        [(0.4, 'Back to downward dog.'), (8, 'Other side. Bring the other knee forward.'),
         (tf, 'Fold forward, and breathe.')], tip='Front foot flexed. Breathe.', beeps=False)
    seg('Seated forward fold', 60, [hold(0, 'seatfold', 3.0)],
        [(0.4, 'Come to sit with your legs long. Inhale, lengthen your spine. Exhale, fold forward over your legs.')],
        tip='Lead with the chest, not the head.', beeps=False)
    d = 120
    seg('Supine twist', d, [hold(0, 'twist', 2.0), hold(d / 2, 'twist_l', 3.0)],
        [(0.4, 'Lie on your back. Hug your knees in, then let them fall to one side. Arms open wide.'),
         (d / 2, 'Bring the knees through centre, and over to the other side.')],
        tip='Both shoulders heavy on the mat.', beeps=False)
    seg('Knees to chest', 40, [hold(0, 'kneeschest', 2.0)],
        [(0.4, 'Hug both knees into your chest. Rock gently side to side.')], tip='Massage the lower back.', beeps=False)
    d = 300
    seg('Savasana', d, [hold(0, 'savasana', 3.0)],
        [(0.4, 'Release your legs long, and let your arms rest by your sides. Close your eyes. Let your whole body be heavy.'),
         (120, 'Just breathe.'),
         (d - 25, 'Slowly start to deepen your breath. Wiggle your fingers and toes.')],
        tip='Rest. Nothing to do.', beeps=False)
    seg('Close', 22, [hold(0, 'seat', 3.0)],
        [(0.4, 'Roll onto your side and slowly come up to a seat. Thank you for practising today. Well done.')],
        tip='Well done.', beeps=False)


# ---------- assemble ----------
# MET values from the 2024 Adult Compendium of Physical Activities (pacompendium.com), used for the calorie estimate
MET = dict(rest=1.3,          # lying quietly: savasana, the closing seat
           hatha=2.3,         # 02150 Yoga, Hatha: warm-up, welcome, transitions
           stretch=2.3,       # 02101 Stretching, mild: cool-down
           pilates=2.8,       # 02105 Pilates, general: leg series, seated arm series
           light=2.8,         # 02024 Calisthenics, light (plank, crunches)
           moderate=3.8,      # 02022 Calisthenics, moderate (push-ups, lunges)
           surya=3.5,         # 02180 Yoga, Surya Namaskar
           power=4.0,         # 02160 Yoga, Power
           circ_light=3.5, circ_mod=5.0, circ_bw=6.0)   # 02034 / 02035 / 02032 circuit training
CIRCUIT = {'Chair pulses', 'Mountain climbers', 'Lunge knee drive, side one', 'Lunge knee drive, side two', 'Chair to rise'}
STRENGTH = {'Triceps push-ups', 'Plank and low hover', 'Reverse table dips', 'Reverse table hold',
            "Hover, up dog, child's pose", "Hover, cobra, child's pose"}

def met_for(s, sec, level):
    n = s['name']
    if n in ('Savasana', 'Close'): return MET['rest']
    if n.startswith('Slow sun'): return MET['surya']
    if n.startswith('Sun salutation'): return MET['power'] if level > 1 else MET['surya']
    if n in CIRCUIT: return {3: MET['circ_bw'], 2: MET['circ_mod'], 1: MET['circ_light']}[level]
    if sec == 'Cool-down': return MET['stretch']
    if sec == 'Legs': return MET['pilates']
    if sec == 'Arms': return MET['moderate'] if n in STRENGTH and not (level == 1 and n == 'Plank and low hover') else MET['pilates']
    if sec == 'Core': return MET['moderate'] if level > 1 else MET['light']
    return MET['hatha']

def build_level(level):
    """one level as data: sections, segments (cue texts not yet replaced by ids), total seconds"""
    import coach
    make(level)
    for s in SEGS:
        for c in s['cues']:
            if c['text'] in sanskrit.CUE:
                c['text'] = sanskrit.CUE[c['text']][0]
            if c['text'].startswith('And '):
                c['text'] = c['text'][4].upper() + c['text'][5:]
        s['section_name'] = SECTIONS[s['section']]['name']
        s['cues'] = sorted(s['cues'] + coach.enrich(s), key=lambda c: c['t'])
        for c in s['cues']:
            if c['text'].startswith('And '):
                c['text'] = c['text'][4].upper() + c['text'][5:]
        s['met'] = met_for(s, s['section_name'], level)
        s.pop('section_name', None)
    t = 0.0
    for s in SEGS:
        s['start'] = round(t, 3)
        t += s['dur']
    secs = []
    for sec in SECTIONS:
        st = SEGS[sec['segs'][0]]['start']
        en = SEGS[sec['segs'][-1]]['start'] + SEGS[sec['segs'][-1]]['dur']
        secs.append(dict(name=sec['name'], start=st, dur=round(en - st, 3), first=sec['segs'][0]))
    name, name_tr = [(n, ntr) for l, n, ntr in LEVELS if l == level][0]
    return dict(id=level, name=name, name_tr=name_tr, total=t, sections=secs, segments=list(SEGS))

def build_all():
    """all levels; cue texts, poses and Sanskrit names are shared so one voice sprite serves every level"""
    levels = [build_level(l) for l, _, _ in LEVELS]
    texts = sorted({c['text'] for lv in levels for s in lv['segments'] for c in s['cues']})
    ids = {x: i for i, x in enumerate(texts)}
    used = set()
    for lv in levels:
        for s in lv['segments']:
            for c in s['cues']:
                c['id'] = ids[c['text']]
            for p in s['parts']:
                used.update(p['poses'])
    poses = {k: X[k] for k in used}
    sk = {k: sanskrit.POSE_SK[k] for k in used if k in sanskrit.POSE_SK}
    return dict(levels=levels, texts=texts, poses=poses, sk=sk)

if __name__ == '__main__':
    data = build_all()
    for lv in data['levels']:
        print(f"{lv['name']:13s} {lv['total']:6.0f} s = {lv['total'] / 60:5.1f} min, {len(lv['segments'])} segments")
        for sec in lv['sections']:
            print(f"    {sec['name']:12s} {sec['dur'] / 60:5.1f} min")
        for s in lv['segments']:
            for c in s['cues']:
                assert c['t'] < s['dur'], (lv['name'], s['name'], c)
            ts = [p['t0'] for p in s['parts']]
            assert ts == sorted(ts) and ts[-1] < s['dur'], (lv['name'], s['name'], ts)
    print('unique cues', len(data['texts']))
