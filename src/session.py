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

# ================= INTRO =================
section('Warm-up')
seg('Welcome', 16, [hold(0, 'seat', 0.1)],
    [(0.6, 'Welcome to your full body flow. A warm-up, yoga cardio, legs, arms, core, and a long cool-down. '
           'Grab your mat and some water, and let\'s begin.')],
    tip='Mat, water, and about eighty minutes.', beeps=False)

# ================= WARM-UP =================
seg('Breathe and roll the shoulders', 75,
    [hold(0, 'seat', 1.0), loop(12, ['seat_sh_fwd', 'seat_sh_up'], 6, 1.0), loop(30, ['seat_sh_back', 'seat_sh_up'], 6, 1.0),
     loop(48, ['seat', 'seat_tilt_r', 'seat', 'seat_tilt_l'], 12)],
    [(0.4, 'Come to a comfortable seat. Close your eyes and take a few slow, deep breaths.'),
     (12, 'Roll your shoulders forward. Up, forward and down.'),
     (30, 'Now roll them back. Up, back and down, away from your ears.'),
     (48, 'Now gently tilt your head. Right ear toward the right shoulder. Then the left.')],
    tip='Slow breaths. Shoulders down, neck soft.')
WR = ['seat_wr_up', 'seat_wr_out', 'seat_wr_down', 'seat_wr_in']
seg('Wrists and ankles', 60,
    [hold(0, 'seat_wr_up', 1.2), loop(3, WR, 3.2, 0.6), loop(16, WR[::-1], 3.2, 0.6),
     hold(30, 'staff', 1.6), loop(33, ['staff', 'staff_mid', 'staff_point', 'staff_mid'], 4.0, 0.8)],
    [(0.4, 'Reach your arms forward and circle your wrists, slowly.'),
     (16, 'Now the other direction.'),
     (30, 'Stretch your legs out in front, Dandasana. Circle your ankles, slowly.'),
     (46, 'Other direction. Then point and flex your feet.')],
    tip='Slow circles, both directions.')
seg('Cat–cow', 60, [hold(0, 'table', 1.6), loop(4, ['cow', 'cat'], 8, 1.6)],
    [(0.4, 'Come onto all fours. Wrists under shoulders, knees under hips.')],
    tip='Inhale: belly down, gaze up. Exhale: round the back.')
seg('Bird dog', 60, [hold(0, 'table', 1.0), loop(3, ['birddog', 'table', 'birddog2', 'table'], 9, 1.2)],
    [(0.4, 'Reach one arm forward and the opposite leg back. Then switch sides. Slow and steady.')],
    tip='Opposite arm and leg. Hips stay level.')
seg('Down dog, pedal the feet', 60,
    [hold(0, 'downdog', 1.8), loop(6, ['downdog', 'downdog_pedal', 'downdog', 'downdog_pedal2'], 4, 1.0)],
    [(0.4, 'Tuck your toes and lift your hips into downward dog.'),
     (6, 'Pedal out your feet. Bend one knee, then the other.'),
     (36, 'Let your head hang. Breathe into the backs of your legs.')],
    tip='Bend one knee, then the other.')
seg('Arm circles', 60,
    [hold(0, 'stand_front', 2.5), loop(8, ['stand_out_hi', 'stand_out', 'stand_out_lo', 'stand_out'], 1.6, 1.0)],
    [(0.4, 'Walk your hands back to your feet, and slowly roll up to standing.'),
     (8, 'Open your arms out to the sides, and make big, slow circles.'),
     (34, 'And reverse the circles.')],
    tip='Big, slow circles. Then reverse.')
seg('Side bends', 60,
    [hold(0, 'stand_up', 1.2), loop(4.2, ['stand_up', 'sidebend_l', 'stand_up', 'sidebend_r'], 10, 1.0)],
    [(0.4, 'Reach both arms up. Exhale, and bend to one side.')],
    tip='Arms up. Bend side to side with the breath.')
p, c, t = flow(SUN_A, 3, [5, 5, 4, 5, 4, 4, 5, 5, 5, 5, 4, 5, 5, 5], 1.6)
seg('Slow sun salutation A', round(t), p, c, tip='Three slow rounds. One breath per movement.', beeps=False)
seg('Low lunge', 60, [hold(0, 'lowlunge', 2.0), hold(30, 'lowlunge_l', 2.4)],
    [(0.4, 'Step one foot back and lower the knee into a low lunge. Arms up, sink the hips.'),
     (30, 'Switch sides.')],
    tip='Front knee over ankle. Arms reach up.')

# ================= YOGA CARDIO =================
section('Yoga cardio')
seg('Get ready', 15, [hold(0, 'mountain', 2.0)],
    [(0.4, 'Now we raise the heart rate. One breath per movement. Stay light on your feet, and keep breathing.')],
    tip='Keep moving. Breathe through the nose if you can.', beeps=False)
import sanskrit
p, c, t = flow(SUN_A_FAST, 5, 3, 1.0, alt=sanskrit.SUN_A_FAST_SK)
seg('Sun salutation A × 5', round(t), p, c, tip='One breath, one movement. Keep the pace.', beeps=False, short='Sun A × 5')
seg('Shake it out', 15, [loop(0, ['stand_out_lo', 'stand_front'], 0.7, 1.0)],
    [(0.4, 'Nice. Shake out your arms. Sun salutation B is next.')], tip='Shake out the arms and legs.')
p, c, t = flow(SUN_B_FAST, 5, 3, 1.0, alt=sanskrit.SUN_B_FAST_SK)
seg('Sun salutation B × 5', round(t), p, c, tip='Chair, warrior one each side. Keep it flowing.', beeps=False, short='Sun B × 5')
seg('Shake it out', 15, [loop(0, ['stand_out_lo', 'stand_front'], 0.7, 1.0)],
    [(0.9, 'Shake it out. Three rounds of a cardio circuit are next. Forty-five seconds each.')],
    tip='Circuit next: 3 rounds, 45 seconds each.')
for r in range(3):
    pre = ['Round one. ', 'Round two. ', 'Last round. '][r]
    seg('Chair pulses', 45, [hold(0, 'chair', 1.4), loop(2, ['chair', 'chair_low'], 1.4, 0.8)],
        [(0.3, pre + 'Chair pose pulses. Sit low, and pulse up and down. Weight in your heels.'),
         (25, 'Stay low. Keep the chest lifted.')],
        tip='Sit low, pulse. Weight in the heels.')
    seg('Mountain climbers', 45, [hold(0, 'plank', 1.6), loop(3, ['mclimb1', 'plank', 'mclimb2', 'plank'], 1.4, 0.8)],
        [(0.3, 'Hands down, step back to plank. Mountain climbers. Drive one knee in, then the other.'),
         (25, 'Hips low. Find your rhythm.')],
        tip='Knee to chest, switch. Hips low.')
    seg('Lunge knee drive, side one', 45,
        [hold(0, 'crescent_run', 2.0), loop(3, ['crescent_run', 'kneedrive'], 3.2, 0.9)],
        [(0.3, 'Stand up and step one foot back into a high lunge. Drive the back knee up as you rise, then step it back.'),
         (28, 'Use your arms. Keep going.')],
        tip='Back knee drives up, step back.')
    seg('Lunge knee drive, side two', 45,
        [hold(0, 'crescent_run_l', 1.6), loop(3, ['crescent_run_l', 'kneedrive_l'], 3.2, 0.9)],
        [(0.3, 'Switch sides. Other leg steps back, and drive the knee up.'),
         (28, 'Strong standing leg.')],
        tip='Same on the other side.')
    seg('Chair to rise', 45, [hold(0, 'chair', 1.4), loop(2, ['chair', 'rise_toes'], 3.0, 0.8)],
        [(0.3, 'Chair to rise. Sit back into chair, then rise all the way up onto your toes, arms reaching high.'),
         (25, 'Last push. You\'ve got this.' if r == 2 else 'Heels lift high. Keep breathing.')],
        tip='Sit low, then rise onto your toes, arms up.')

# ================= LEGS =================
section('Legs')
def leg_side(m, first):
    sfx = '_m' if m else ''
    side = 'side one' if first else 'side two'
    seg('Kneeling side kicks', 50,
        [hold(0, 'kneel_side' + sfx, 2.2), loop(5, ['kneel_side' + sfx, 'kneel_kick' + sfx], 3.2, 1.3)],
        [(0.3, ('Come up to your knees and extend one leg out to the side. Arms open.' if first else
                'Other side. Extend the other leg out to the side. Arms open.')),
         (6, 'Place one hand down and kick the straight leg up. Then come back to centre.'),
         (32, 'Point your toes. Keep your core strong.')],
        tip='Hand down, kick the straight leg up, back to centre.', short='Side kicks, ' + side)
    seg('Hold and pulse', 40,
        [hold(0, 'kneel_hold' + sfx, 1.4), loop(10, ['kneel_hold' + sfx, 'kneel_hold_hi' + sfx], 0.8, 0.6)],
        [(0.3, 'Kick it up and hold it there. Hand to your waist. Don\'t let the leg drop.'),
         (10, 'Now pulse it up. Small and controlled.')],
        tip='Leg stays up. Tiny pulses.')
    seg('Inner thigh lifts', 45,
        [hold(0, 'lie_inner' + sfx, 2.6), loop(5, ['lie_inner' + sfx, 'lie_inner_up' + sfx], 3.2, 1.0)],
        [(0.3, 'Lie down on your side, head resting on your bottom arm. Bend the top knee and place that foot in front.'),
         (6.6, 'Lift the bottom leg, and lower. It is not about height. Feel the inner thigh.')],
        tip='Bottom leg lifts. Height doesn\'t matter.')
    seg('Inner thigh pulses', 30,
        [hold(0, 'lie_inner_up' + sfx, 1.0), loop(6, ['lie_inner_up' + sfx, 'lie_inner_hi' + sfx], 0.8, 0.5)],
        [(0.3, 'Hold the leg up. Breathe.'), (6, 'Now tiny pulses.')],
        tip='Hold, then tiny pulses.')
    seg('Dancer kicks', 45,
        [hold(0, 'lie_base' + sfx, 1.6), loop(4, ['lie_base' + sfx, 'lie_kick' + sfx], 3.4, 1.0)],
        [(0.3, 'Extend the top leg long. Kick it up high, then lower it slowly, with control.'),
         (25, 'Like a ballet dancer. Long, pointed leg.')],
        tip='Kick up, lower slowly with control.')
    seg('Kick and tap', 50,
        [hold(0, 'lie2_base' + sfx, 1.6), loop(4, ['lie2_base' + sfx, 'lie2_kick' + sfx, 'lie2_tap' + sfx], 4.8, 0.9)],
        [(0.3, 'Head rests on your bottom arm. Kick the top leg up, stop, then lift the bottom leg to tap the feet together.'),
         (30, 'Inner and outer thighs. Keep breathing.')],
        tip='Kick, stop, lift the bottom leg to tap.')
    seg('Glute taps', 50,
        [hold(0, 'lie_glute_dn' + sfx, 1.6), loop(4, ['lie_glute_dn' + sfx, 'lie_glute_up' + sfx], 3.0, 0.9)],
        [(0.3, 'Bend the bottom knee and bring the top leg forward. Top arm reaches up. Tap your toes down, and lift.'),
         (30, 'Full body engaged. Never hold your breath.')],
        tip='Top leg forward. Tap the toes, lift.')
leg_side(False, True)
seg('Switch sides', 10, [hold(0, 'kneel_side_m', 2.5)],
    [(0.3, 'Come back up to your knees. Let\'s do the other side.')], tip='Other side next.', beeps=False)
leg_side(True, False)

# ================= ARMS =================
section('Arms')
seg('Triceps push-ups', 40, [hold(0, 'kp_up', 2.4), loop(4, ['kp_up', 'kp_down'], 3.4, 1.2)],
    [(0.3, 'Come into a knee plank. Elbows hug in and point back. Lower down, press up.'),
     (24, 'Triceps, not chest. Keep going.')],
    tip='Knees down. Elbows hug in, point back.')
seg('Plank and low hover', 40, [hold(0, 'plank', 1.4), hold(10, 'chaturanga', 1.6), hold(26, 'plank', 1.4)],
    [(0.3, 'Tuck your toes into plank. Navel in.'),
     (10, 'Lower halfway and hover. Elbows over wrists. Hold.'),
     (26, 'Press back up to plank. Breathe.')],
    tip='Plank, hover halfway, back to plank.')
seg('Triceps push-ups', 40, [hold(0, 'kp_up', 1.4), loop(3, ['kp_up', 'kp_down'], 3.4, 1.2)],
    [(0.3, 'Knees down, another set. Stay in full plank if you feel strong.')],
    tip='Option: full plank.')
seg('Hover, up dog, child\'s pose', 30,
    [hold(0, 'plank', 1.4), hold(3, 'chaturanga', 1.6), hold(16, 'updog', 1.6), hold(22, 'child', 2.2)],
    [(0.3, 'Tuck the toes, and lower to a hover. Hold.'), (16, 'Release into upward dog.'),
     (22, 'And sit back into child\'s pose.')],
    tip='Hover, up dog, rest.', short='Hover to child\'s pose')
seg('Front, side, up, side', 45,
    [hold(0, 'seat', 2.6), loop(5, ['seat_front', 'seat_out', 'seat_up', 'seat_out'], 6.4, 0.9)],
    [(0.3, 'Come to a comfortable seat. Arms long. Forward, side, up, side.'),
     (24, 'Shoulders down, arms strong. It burns soon. Stay with it.')],
    tip='Straight, strong arms. Shoulders down.')
seg('Squeeze and reach', 30, [loop(0, ['seat_squeeze', 'seat_front'], 3.4, 0.9)],
    [(0.3, 'Bend the elbows, squeeze your shoulder blades together, then reach forward.')],
    tip='Squeeze the shoulder blades, reach.')
seg('Cactus rotations', 30, [hold(0, 'seat_cactus', 1.2), loop(2, ['seat_cactus', 'seat_cactus_fwd'], 3.2, 0.8)],
    [(0.3, 'Elbows at shoulder height, bent to ninety degrees. Rotate the forearms forward, and back up.')],
    tip='Elbows stay level. Only the forearms move.')
seg('Elbows in and open', 30, [loop(0, ['seat_cactus', 'seat_elbows_in'], 3.2, 0.8)],
    [(0.3, 'Bring the elbows together in front of your face, then open wide.')],
    tip='Elbows stay at shoulder height.')
seg('Elbow pulses', 50,
    [loop(0, ['seat_cactus', 'seat_cactus_hi'], 0.6, 0.6), loop(25, ['seat_elbows_in', 'seat_elbows_in_hi'], 0.6, 0.8)],
    [(0.3, 'Elbows wide, and pulse them up. Tiny lifts.'), (25, 'Now elbows together, and keep pulsing up.')],
    tip='Tiny lifts. Shoulders away from ears.')
seg('Arm circles', 40, [loop(0, ['seat_out_hi', 'seat_out', 'seat_out_lo', 'seat_out'], 0.9, 0.9)],
    [(0.3, 'Arms out to the sides. Small circles forward.'), (20, 'And reverse.')],
    tip='Small circles. Neck long.')
seg('Pulse back', 20, [loop(0, ['seat_out', 'seat_out_lo'], 0.7, 0.6)],
    [(0.3, 'Open the palms and pulse the arms back. Squeeze the shoulder blades.')],
    tip='Arms stay at shoulder height.')
seg('Hold', 20, [hold(0, 'seat_out', 0.6)],
    [(0.3, 'Palms down. Just hold. Don\'t let the arms drop.'), (17, 'And release.')],
    tip='Don\'t let the arms drop.')
seg('Reverse table dips', 45, [hold(0, 'revtable', 2.4), loop(5, ['revtable', 'revtable_dip'], 3.4, 1.2)],
    [(0.3, 'Feet flat, hands behind you, fingers toward your feet. Lift your hips. Bend the elbows, and press back up.'),
     (28, 'Hips stay high. Last few.')],
    tip='Hips high. Bend and straighten the elbows.')
seg('Reverse table hold', 15, [hold(0, 'revtable_open', 1.4)],
    [(0.3, 'Lift the hips high and let your head drop back. Breathe.')], tip='Open the chest. Breathe.')

# ================= CORE =================
section('Core')
for r in range(2):
    seg('Boat pose', 40, [hold(0, 'boat', 2.4)],
        [(0.3, ('Round one. ' if r == 0 else 'Round two. ') + 'Sit down, lean back, and lift your legs into boat pose. Long spine, arms reach forward.'),
         (24, 'Bend the knees if you need to.')], tip='Long spine. Bend the knees if needed.')
    seg('Forearm plank', 50, [hold(0, 'fplank', 2.4)],
        [(0.3, 'Come onto your forearms into a plank. Draw the navel to the spine with every exhale.'),
         (30, 'Hold it. Breathe.')], tip='Navel to spine on every exhale.')
    seg('Side plank, right', 35, [hold(0, 'sideplank', 1.8)],
        [(0.3, 'Roll onto one hand for side plank. Stack your feet and lift the top arm.')],
        tip='Hips high. Option: bottom knee down.', short='Side plank R')
    seg('Side plank, left', 35, [hold(0, 'sideplank_l', 1.8)],
        [(0.3, 'Other side.')], tip='Hips high.', short='Side plank L')
    seg('Dead bug', 50, [hold(0, 'deadbug', 2.4), loop(5, ['deadbug', 'deadbug_a', 'deadbug', 'deadbug_b'], 6.8, 1.3)],
        [(0.3, 'Lie on your back. Arms up, knees over hips. Lower the opposite arm and leg, then switch.'),
         (30, 'Keep your lower back on the mat.')], tip='Lower back stays on the mat.')
    seg('Plank to dolphin', 50, [hold(0, 'fplank', 2.4), loop(4, ['fplank', 'dolphin'], 3.6, 1.4)],
        [(0.3, 'Forearm plank. Lift your hips up into dolphin, then lower back to plank.'),
         (32, 'Shoulders over elbows.' if r == 0 else 'Last one. Strong finish.')],
        tip='Hips up, then back to plank.')
    if r == 0:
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
seg('Cross-body stretch', 60, [hold(0, 'crossbody', 3.0), hold(30, 'crossbody_l', 2.0)],
    [(0.4, 'Roll up slowly. Bring one arm across your chest and hug it in.'), (30, 'Switch arms.')],
    tip='Shoulder down, hug the arm in.', beeps=False)
seg('Triceps stretch', 60, [hold(0, 'triceps', 2.0), hold(30, 'triceps_l', 2.0)],
    [(0.4, 'Reach one arm up, bend the elbow, and drop the hand behind your head. Gently press the elbow.'),
     (30, 'Other side.')], tip='Gentle pressure on the elbow.', beeps=False)
seg('Pigeon, side one', 70, [hold(0, 'downdog', 3.0), hold(8, 'pigeon', 2.5), hold(35, 'pigeon_fold', 3.0)],
    [(0.4, 'Come down to all fours, and lift into downward dog.'),
     (8, 'Bring one knee forward behind your wrist, and lay the back leg long. Keep the front foot flexed.'),
     (35, 'If it feels good, walk your hands forward and fold.')], tip='Front foot flexed. Hips square.', beeps=False)
seg('Pigeon, side two', 70, [hold(0, 'downdog_m', 2.0), hold(8, 'pigeon_m', 2.5), hold(35, 'pigeon_fold_m', 3.0)],
    [(0.4, 'Back to downward dog.'), (8, 'Other side. Bring the other knee forward.'),
     (35, 'Fold forward, and breathe.')], tip='Front foot flexed. Breathe.', beeps=False)
seg('Seated forward fold', 60, [hold(0, 'seatfold', 3.0)],
    [(0.4, 'Come to sit with your legs long. Inhale, lengthen your spine. Exhale, fold forward over your legs.')],
    tip='Lead with the chest, not the head.', beeps=False)
seg('Supine twist', 120, [hold(0, 'twist', 2.0), hold(60, 'twist_l', 3.0)],
    [(0.4, 'Lie on your back. Hug your knees in, then let them fall to one side. Arms open wide.'),
     (60, 'Bring the knees through centre, and over to the other side.')],
    tip='Both shoulders heavy on the mat.', beeps=False)
seg('Knees to chest', 40, [hold(0, 'kneeschest', 2.0)],
    [(0.4, 'Hug both knees into your chest. Rock gently side to side.')], tip='Massage the lower back.', beeps=False)
seg('Savasana', 300, [hold(0, 'savasana', 3.0)],
    [(0.4, 'Release your legs long, and let your arms rest by your sides. Close your eyes. Let your whole body be heavy.'),
     (120, 'Just breathe.'),
     (275, 'Slowly start to deepen your breath. Wiggle your fingers and toes.')],
    tip='Rest. Nothing to do.', beeps=False)
seg('Close', 22, [hold(0, 'seat', 3.0)],
    [(0.4, 'Roll onto your side and slowly come up to a seat. Thank you for practising today. Well done.')],
    tip='Well done.', beeps=False)

# ---------- assemble ----------
def build():
    import coach
    import sanskrit
    for s in SEGS:
        for c in s['cues']:
            if c['text'] in sanskrit.CUE:
                c['text'] = sanskrit.CUE[c['text']][0]
            if c['text'].startswith('And '):
                c['text'] = c['text'][4].upper() + c['text'][5:]
        s['section_name'] = SECTIONS[s['section']]['name']
        if not s.get('_enriched'):
            s['cues'] = sorted(s['cues'] + coach.enrich(s), key=lambda c: c['t'])
            for c in s['cues']:
                if c['text'].startswith('And '):
                    c['text'] = c['text'][4].upper() + c['text'][5:]
            s['_enriched'] = True
    t = 0.0
    cues = {}
    for s in SEGS:
        s['start'] = round(t, 3)
        for c in s['cues']:
            cues.setdefault(c['text'], None)
        t += s['dur']
    total = t
    secs = []
    for sec in SECTIONS:
        st = SEGS[sec['segs'][0]]['start']
        en = SEGS[sec['segs'][-1]]['start'] + SEGS[sec['segs'][-1]]['dur']
        secs.append(dict(name=sec['name'], start=st, dur=round(en - st, 3), first=sec['segs'][0]))
    texts = sorted(cues)
    ids = {x: i for i, x in enumerate(texts)}
    for s in SEGS:
        for c in s['cues']:
            c['id'] = ids[c['text']]
        s.pop('_enriched', None); s.pop('section_name', None)
    used = set()
    for s in SEGS:
        for p in s['parts']:
            used.update(p['poses'])
    poses = {k: X[k] for k in used}
    sk = {k: sanskrit.POSE_SK[k] for k in used if k in sanskrit.POSE_SK}
    return dict(total=total, sections=secs, segments=SEGS, poses=poses, texts=texts, sk=sk)

if __name__ == '__main__':
    data = build()
    json.dump(data, open('session.json', 'w'), separators=(',', ':'))
    print('total', data['total'], 'sec =', round(data['total'] / 60, 1), 'min; segments', len(SEGS),
          '; unique cues', len(data['texts']), '; chars', sum(len(x) for x in data['texts']))
    for sec in data['sections']:
        print(f"  {sec['name']:12s} {sec['dur']/60:5.1f} min")
    # check part ordering and cue times inside segment
    for s in SEGS:
        for c in s['cues']:
            assert c['t'] < s['dur'], (s['name'], c)
        ts = [p['t0'] for p in s['parts']]
        assert ts == sorted(ts) and ts[-1] < s['dur'], (s['name'], ts)
