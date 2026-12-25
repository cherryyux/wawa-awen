"""Series 2: King Pigeon (Eka Pada Raja Kapotasana) — Maya's full yoga class, rebuilt from her video
(eka_pada_raja_kapotasana_full_class_v5.mp4, 66:32) with the app's avatar and voice.
Same sections, poses, order and timing as the video; her own sun salutation breath pattern and Tadasana
with arms by the sides (no hands to heart) as in Full Body Flow."""
from session import X, SECTIONS, SEGS, section, seg, hold, loop, flow
from poses import mirror, swap_legs

# side-two versions the class needs
X['crescent_l'] = swap_legs(X['crescent'])
for n in ['kingpigeon', 'kingpigeon_full']:
    X[n + '_m'] = mirror(X[n])

NAME, NAME_TR = 'King Pigeon', 'Kral Güvercin'
SUB = 'Arrive · Opening · Sun salutations · Standing · Backbend · Twists · Hips · Closing'
SUB_TR = 'Varış · Açılış · Güneşe selam · Ayakta · Geriye eğilme · Burgular · Kalçalar · Kapanış'

def est(text):
    return 0.052 * len(text) + 0.74

def breaths(end, dur):
    """breath cues after the spoken instructions, as in the video: one in and out, then a last breath before moving on"""
    out, t = [], round(end + 1.0, 2)
    if t + 8 <= dur - 10:
        out += [(t, 'Breathe in.'), (t + 4, 'Breathe out.')]
        t += 8
    if dur >= 30 and dur - 8 >= t:
        out.append((dur - 8, 'Last breath here.'))
    return out

def pose(name, dur, parts, cues, tip='', short=None, fill=True):
    """a held pose: scripted cues, then optional breath cues filling the rest"""
    end = max((t + est(x) for t, x in cues), default=0)
    seg(name, dur, parts, cues, tip=tip, beeps=False, short=short)
    if fill:
        SEGS[-1]['cues'] += [dict(t=t, text=x, opt=True) for t, x in breaths(end, dur)]

# ---- sun salutations, 4 s a breath, with Maya's pattern after down dog ----
SA_IN = [('arms_up', 'Inhale, arms up. Urdhva Hastasana.'), ('fold', 'Exhale, forward fold. Uttanasana.'),
         ('halflift', 'Inhale, halfway lift. Ardha Uttanasana.'), ('plank', 'Exhale, step back to plank. Phalakasana.'),
         ('plank', 'Inhale, stay in plank.'), ('chaturanga', 'Exhale, lower down. Chaturanga Dandasana.'),
         ('updog', 'Inhale, upward dog. Urdhva Mukha Svanasana.'), ('downdog', 'Exhale, downward dog. Adho Mukha Svanasana.')]
VIN = [('plank', 'Exhale, hands down, step back to plank.'), ('plank', 'Inhale, stay in plank.'),
       ('chaturanga', 'Exhale, lower down. Chaturanga.'), ('updog', 'Inhale, upward dog.'), ('downdog', 'Exhale, downward dog.')]
def W1(side):
    s, l = ('right', '') if side == 'r' else ('left', '_l')
    return [('lunge_hands' + l, f'Inhale, {s} foot between your hands.'), ('w1_prep' + l, 'Exhale, ground the back heel.'),
            ('warrior1' + l, 'Inhale, rise up. Virabhadrasana One.'), ('warrior1' + l, 'Exhale, stay.'),
            ('warrior1' + l, 'Inhale, reach up.')]
OUT_A = [('downdog', 'Inhale in down dog.'), ('fold', 'Exhale, step forward. Uttanasana.'), ('halflift', 'Inhale, halfway lift.'),
         ('fold', 'Exhale, fold.'), ('arms_up', 'Inhale, rise up. Urdhva Hastasana.'), ('mountain', 'Exhale, Tadasana. Arms by your sides.')]
OUT_B = [('downdog', 'Inhale in down dog.'), ('fold', 'Exhale, step forward. Uttanasana.'), ('halflift', 'Inhale, halfway lift.'),
         ('fold', 'Exhale, fold.'), ('chair', 'Inhale, chair pose. Utkatasana.'), ('mountain', 'Exhale, stand tall. Tadasana.')]
SB_IN = [('chair', 'Inhale, bend the knees. Chair pose, Utkatasana.')] + SA_IN[1:]

def sun(name, steps_in, hold_breaths, out, round_word):
    """flow in on the breath, hold down dog (the step into it and the last inhale count as breaths), flow out"""
    durs = [4.6 if round_word else 4] + [4] * (len(steps_in) - 1)   # 'Round two.' needs a little longer
    p, c, t = flow(steps_in, 1, durs, 1.0)
    p2, c2, t2 = flow(out, 1, 4, 1.0)
    hold_s = 8 * (hold_breaths - 1)
    cues = [(c[0][0], round_word + c[0][1])] + c[1:]
    cues.append((round(t + 0.2, 2), {5: 'Stay here for five breaths.', 3: 'Three breaths here.'}[hold_breaths]))
    cues += [(round(x + t + hold_s, 3), y) for x, y in c2]
    parts = p + [(round(x[0] + t + hold_s, 3),) + tuple(x[1:]) for x in p2]
    seg(name, round(t + hold_s + t2), parts, cues, tip='One breath, one movement.', beeps=False, short=name)
    s = SEGS[-1]
    for k in range(hold_breaths - 1):
        s['cues'].append(dict(t=round(t + 8 * k + 4, 2), text='Breathe out.', opt=True))
        if k < hold_breaths - 2:
            s['cues'].append(dict(t=round(t + 8 * k + 8, 2), text='Breathe in.', opt=True))
    s['cues'].sort(key=lambda c: c['t'])

def make():
    SECTIONS.clear(); SEGS.clear()
    # ================= 01 ARRIVE =================
    section('Arrive')
    seg('Welcome', 32, [hold(0, 'seat', 0.1)],
        [(0.6, 'Welcome. This practice builds slowly toward Eka Pada Raja Kapotasana, the King Pigeon pose.'),
         (7.2, "We'll warm up the spine, open the hips and the front of the body, and finish with a long rest."),
         (13, 'Keep a block or a strap nearby if you have them.')],
        tip='A mat, and a block or strap if you have one.', beeps=False)
    pose('Easy seat', 48, [hold(0, 'seat', 1.0)],
         [(0.3, 'Easy seat, Sukhasana.'),
          (2.8, 'Come to a comfortable seat and close your eyes. Breathe in slowly through the nose for four counts, and out for four counts.'),
          (11, 'Let the breath become slow and even.')],
         tip='Sit tall, shoulders soft. Breathe through the nose.')
    # ================= 02 OPENING =================
    section('Opening')
    pose("Child's pose", 72, [hold(0, 'table', 1.6), hold(4, 'child', 2.4)],
         [(0.3, 'Come onto your hands and knees, then send your hips back toward your heels.'),
          (5, "Rest your forehead down and reach your arms forward. Child's pose, Balasana."),
          (11, 'Let the belly soften against the thighs. Breathe into the back of the ribs, and feel the whole back body widen as you inhale.'),
          (19, 'Let each exhale settle you a little deeper.')],
         tip='Big toes together, knees apart. Breathe into the back ribs.')
    seg('Tabletop', 16, [hold(0, 'table', 2.0)],
        [(0.3, 'Slowly walk the hands back and come up to tabletop, Bharmanasana. Wrists under shoulders, knees under hips. '
               "We'll move with the breath. Cat and cow.")],
        tip='Wrists under shoulders, knees under hips.', beeps=False)
    seg('Cat–cow', 48, [loop(0, ['cow', 'cat'], 8, 1.6)],
        [(0.15, 'Inhale, cow pose. Bitilasana.'), (4.15, 'Exhale, cat pose. Marjaryasana.'),
         (8.15, 'Inhale, drop the belly, lift the gaze.'), (12.15, 'Exhale, round the spine.')]
        + [(16.15 + 8 * k, 'Inhale, cow.') for k in range(4)] + [(20.15 + 8 * k, 'Exhale, cat.') for k in range(4)],
        tip='Inhale cow, exhale cat.', beeps=False)
    seg('Neutral spine', 8, [hold(0, 'table', 1.4)], [(0.3, 'Come back to a neutral spine in tabletop.')],
        tip='Press the floor away.', beeps=False)
    pose('Bird dog', 80, [hold(0, 'birddog', 1.6), hold(40, 'table', 1.2), hold(42, 'birddog2', 1.6)],
         [(0.3, 'Reach your right arm forward and your left leg straight back.'),
          (5, 'Bird dog, Dandayamana Bharmanasana.'),
          (8.5, 'Press the floor away with the standing hand. Draw the navel in and keep the hips level. One long line from the fingertips to the heel.'),
          (24.5, 'Breathe in.'), (28.5, 'Breathe out.'), (32.5, 'Last breath here.'),
          (40, 'Lower down and switch sides. Left arm forward, right leg back.'),
          (46, 'Bird dog. Steady breath. Keep the hips square, and stay long through the spine.')],
         tip='Hips level, navel draws in. Reach long both ways.')
    pose('Downward dog', 56, [hold(0, 'table', 1.2), hold(2, 'downdog', 2.4), loop(30, ['downdog_pedal', 'downdog_pedal2'], 3.0, 1.2)],
         [(0.3, 'Back to tabletop. Tuck your toes and lift your hips up and back.'),
          (5, 'Downward-facing dog, Adho Mukha Svanasana. Spread the fingers wide and press through the whole hand.'),
          (12, 'Bend the knees as much as you need to lengthen the spine. Let the head hang heavy between the arms.'),
          (30, 'You can pedal the feet.')],
         tip='Hands shoulder-width. Knees soft, spine long.')
    # ================= 03 SUN SALUTATIONS =================
    section('Sun salutations')
    seg('Standing forward fold', 16, [hold(0, 'fold', 3.0)],
        [(0.3, 'Walk your feet up to your hands, and hang in a standing forward fold. Uttanasana.'), (7, 'Let the head be heavy.')],
        tip='Knees soft. Head heavy.', beeps=False)
    seg('Mountain pose', 24, [hold(0, 'fold', 0.5), hold(3, 'mountain', 4.0)],
        [(0.3, 'Bend your knees and slowly roll up to stand, one vertebra at a time.'),
         (6, 'Mountain pose, Tadasana. Arms by your sides.'),
         (10, 'Next is Surya Namaskar, the sun salutation. One breath, one movement. Whenever you lower down, you can bring the knees to the mat.')],
        tip='Feet hip-width, weight even.', beeps=False)
    sun('Sun salutation A', SA_IN, 5, OUT_A, '')
    sun('Sun salutation A', SA_IN, 3, OUT_A, 'Round two. ')
    seg('Pause', 16, [hold(0, 'mountain', 1.0)],
        [(0.3, 'Pause here. Next, Sun Salutation B. It adds chair pose and warrior one.')],
        tip='Stand tall. Notice the breath.', beeps=False)
    for r, (hs, word) in enumerate([(5, ''), (3, 'Round two. ')]):
        sun('Sun salutation B', SB_IN + W1('r') + VIN + W1('l') + VIN, hs, OUT_B, word)
    # ================= 04 STANDING SERIES 1 =================
    section('Standing 1')
    for side in ('r', 'l'):
        s, o, l = ('right', 'left', '') if side == 'r' else ('left', 'right', '_l')
        if side == 'r':
            seg('Wide stance', 8, [hold(0, 'stand_wide', 2.4)],
                [(0.3, "Turn to face the long side of your mat, and step your feet wide apart, about a leg's length. Hands to your hips.")],
                tip='Feet wide, parallel. Hands on hips.', beeps=False)
        pose('Warrior II', 48, [hold(0, 'warrior2' + l, 2.4)],
             [(0.3, f'Turn your {s} toes out and bend the {s} knee over the ankle. Open the arms wide.'),
              (6, 'Warrior Two, Virabhadrasana Two.'),
              (9.5, f'Press into the outer edge of the back foot, and keep the {s} knee tracking over the toes.'),
              (16, f'Shoulders soften down, and gaze over the {s} fingertips.')],
             tip='Front knee over the ankle. Gaze over the front fingertips.')
        pose('Extended side angle', 48, [hold(0, 'sideangle' + l, 2.4)],
             [(0.3, f'Bring the {s} forearm to the thigh, or the hand to the floor outside the foot. Reach the {o} arm over the ear.'),
              (8, 'Extended side angle, Utthita Parsvakonasana.'),
              (12, 'Make one long line from the outer edge of the back foot to the fingertips. Roll the top ribs open toward the ceiling.')],
             tip='One line from the back foot to the fingers.')
        pose('Reverse side angle', 40, [hold(0, 'revwarrior' + l, 2.4)],
             [(0.3, f'Inhale, sweep the {s} arm up and back. The {o} hand rests lightly on the back leg.'),
              (6, 'Reverse side angle, Viparita Parsvakonasana. Keep the front knee deeply bent, and lengthen through the whole side of the waist.')],
             tip='Front knee stays bent. Lengthen the side waist.')
        pose('Triangle', 48, [hold(0, 'warrior2' + l, 1.4), hold(3, 'triangle' + l, 2.4)],
             [(0.3, f'Straighten the {s} leg.'),
              (2.6, f'Reach forward, then lower the {s} hand to the shin or a block, and lift the {o} arm up.'),
              (8.6, 'Triangle, Utthita Trikonasana.'),
              (11.6, 'Lengthen both sides of the waist equally. Stack the shoulders, and let the chest turn toward the ceiling.')],
             tip='Front leg straight, not locked. Stack the shoulders.')
        pose('Goddess', 48, [hold(0, 'goddess', 2.4)],
             [(0.3, 'Come up to stand and turn both feet out. Bend the knees deeply, right over the toes. Arms in cactus.'),
              (7.5, 'Goddess, Utkata Konasana.'),
              (10, 'Drop the tailbone and lift the chest. Press the knees open toward the little toes.')],
             tip='Knees over toes. Tailbone down, chest lifted.')
        pose('Wide-legged forward fold', 64, [hold(0, 'stand_wide', 1.6), hold(6, 'prasarita', 3.0)],
             [(0.3, 'Straighten your legs and turn the toes slightly in. Hands to your hips. Inhale to lengthen, exhale and fold forward, hands to the floor.'),
              (9.4, 'Wide-legged forward fold, Prasarita Padottanasana.'),
              (13.2, 'Let the head hang. Shift your weight slightly forward into the balls of the feet. Each exhale, release a little deeper.')],
             tip='Toes slightly in. Fold from the hips.')
        seg('Wide stance', 8, [hold(0, 'stand_wide', 2.4)],
            [(0.3, 'Hands to the hips, and inhale all the way up to stand.' + (' Now the left side.' if side == 'r' else ''))],
            tip='Rise with a long spine.', beeps=False)
    # ================= 05 STANDING SERIES 2 =================
    section('Standing 2')
    for side in ('r', 'l'):
        s, o = ('right', 'left') if side == 'r' else ('left', 'right')
        l, fl = ('', '') if side == 'r' else ('_l', '_l')
        seg('Mountain pose', 8, [hold(0, 'mountain', 2.4)],
            [(0.3, 'Come to the top of your mat, feet together. Mountain pose, Tadasana.' if side == 'r'
              else 'Mountain pose, Tadasana, at the top of your mat. Now the left side.')],
            tip='Feet together. Stand tall.', beeps=False)
        pose('High lunge', 48, [hold(0, 'crescent' + fl, 2.4)],
             [(0.3, f'Step your {o} foot back, {s} knee over the ankle. Sweep the arms up.'),
              (5.5, 'High lunge, Ashta Chandrasana.'),
              (8.5, 'Keep the back leg strong and straight, and the back heel lifted. Draw the lower belly in, and reach up through the fingertips.')],
             tip='Back leg long, heel lifted.')
        pose('Warrior III', 48, [hold(0, 'warrior3' + fl, 2.6)],
             [(0.3, f'Lean forward, shift your weight into the {s} foot, and float the {o} leg up behind you.'),
              (7, 'Warrior Three, Virabhadrasana Three.'),
              (10, f'Square the hips toward the floor. Reach back through the {o} heel and forward through the fingertips.')],
             tip=f'Balance on the {s} leg. Hips square.')
        pose('Half moon', 48, [hold(0, 'halfmoon' + l, 2.6)],
             [(0.3, f'Lower the {s} hand to the floor or a block, a little ahead of the foot. Open the hips and the chest, top arm reaching up.'),
              (8.5, 'Half moon, Ardha Chandrasana.'),
              (11, f'Keep the standing leg strong. Flex the lifted foot, and stack the {o} hip over the {s}.')],
             tip='Hand to the floor or a block. Stack the hips.')
        pose('Revolved half moon', 48, [hold(0, 'revhalfmoon' + l, 2.6)],
             [(0.3, f'Bring the {o} hand down, square the hips to the floor again, and twist open to the {s}, {s} arm reaching up.'),
              (8, 'Revolved half moon, Parivrtta Ardha Chandrasana.'),
              (11.5, 'Lengthen the spine before you twist. Keep pressing back through the lifted heel.')],
             tip='Lengthen, then twist.')
        pose('Hand to big toe', 56, [hold(0, 'mountain', 2.0), hold(4, 'bigtoe' + fl, 2.4)],
             [(0.3, f'Slowly come up to stand on the {s} leg.'),
              (3.5, f'Draw the {o} knee in, catch the big toe with the {o} hand, and extend the leg forward. Keep the knee bent, or use a strap.'),
              (12, 'Hand to big toe pose, Utthita Hasta Padangusthasana.'),
              (16.5, 'Stand tall through the standing leg. Keep both hips level, and lift the chest.')],
             tip='Standing leg strong. Strap or bent knee are welcome.')
        pose('Tree', 48, [hold(0, 'tree' + l, 2.4)],
             [(0.3, f'Release the leg, and place the {o} foot on the inner {s} thigh or calf. Never on the knee.'),
              (6.5, 'Tree pose, Vrksasana.'),
              (9, 'Press the foot and the leg into each other. Hands at your heart, or reach them up overhead.')],
             tip='Foot to the inner thigh or calf, never on the knee.')
        pose('Standing pigeon', 48, [hold(0, 'standpigeon' + fl, 2.4)],
             [(0.3, f'Cross the {o} ankle over the {s} knee. Flex the foot, and sit back as if into a chair.'),
              (6.5, 'Standing pigeon, Eka Pada Utkatasana.'),
              (9.8, f'Sink the hips back and down, and lengthen the spine forward. Feel the outer {o} hip begin to open.')],
             tip='Flex the foot, sit back. Long spine.')
        pose('Warrior III', 32, [hold(0, 'warrior3' + fl, 2.4)],
             [(0.3, f'Hinge forward and extend the {o} leg back.'), (3.5, 'Warrior Three. Steady and strong.')],
             tip='Hips square. Steady gaze.')
        pose('High lunge', 32, [hold(0, 'crescent' + fl, 2.4)],
             [(0.3, f'Step the {o} foot back to the floor. Arms reach up.'), (3.8, 'High lunge, Ashta Chandrasana.')],
             tip='Back heel lifted. Arms reach up.')
        seg('Mountain pose', 8, [hold(0, 'mountain', 2.4)],
            [(0.3, f'Step the {o} foot forward to meet the {s}. Mountain pose, Tadasana.')], tip='Stand tall.', beeps=False)
        pose('Garland pose', 48, [hold(0, 'malasana', 3.0)],
             [(0.3, 'Turn your toes out, bend the knees, and lower your hips into a squat.'),
              (5, 'Garland pose, Malasana.'),
              (7.6, 'Press the elbows into the knees, palms together. Lift the chest and lengthen the spine. Heels can rest on a folded blanket.')],
             tip='Heels down. Elbows press the knees open.')
    # ================= 06 BACKBEND =================
    section('Backbend')
    seg('Kneeling', 16, [hold(0, 'kneeltall', 2.4)],
        [(0.3, 'From the squat, lower onto your knees, hip-width apart, and kneel tall. Hands to the lower back, fingers pointing down.')],
        tip='Knees hip-width. Hands on the lower back.', beeps=False)
    for k in range(2):
        pose('Camel', 48, [hold(0, 'kneeltall', 1.0), hold(4, 'camel', 3.0)],
             ([(0.3, 'Inhale, lift the chest.'), (4, 'Exhale, lean back, and reach the hands to your heels, one at a time.'),
               (9, 'Camel pose, Ustrasana.'),
               (11.5, 'Keep the hips over the knees, and keep lifting the heart toward the ceiling. The head can follow last, or stay with the chin tucked. Hands can stay on the lower back.')]
              if k == 0 else
              [(0.3, 'Once more. Inhale, lift the heart. Exhale, lean back.'), (5, 'Camel pose, Ustrasana.'),
               (8, 'Breathe into the front of the body.')]),
             tip='Hips over the knees. Lift the heart first.')
        pose('Rest on the heels', 32, [hold(0, 'vajrasana', 3.0)],
             [(0.3, 'Inhale, lead with the heart to come up slowly. Sit back on your heels.'), (5.5, 'Thunderbolt pose, Vajrasana.')]
             + ([(8.5, 'Pause, and notice the effects of the backbend.')] if k == 0 else []),
             tip='Notice the breath.')
    pose("Child's pose", 40, [hold(0, 'child', 2.4)],
         [(0.3, "Fold forward over your knees. Child's pose, Balasana."), (5, 'Let the back round and soften.')],
         tip='Counterpose. Let the back round and rest.')
    # ================= 07 TWISTS =================
    section('Twists')
    pose("Bharadvaja's twist", 104, [hold(0, 'bharadvaja', 3.0), hold(52, 'vajrasana', 1.5), hold(55, 'bharadvaja_l', 3.0)],
         [(0.3, 'Come to sit, and swing both legs to the left, feet beside the left hip.'),
          (5, 'Inhale to sit tall. Exhale, and twist to the right. Left hand to the right knee, right hand behind you.'),
          (12, "Bharadvaja's twist, Bharadvajasana."),
          (15, 'Lengthen up as you inhale, and turn a little more as you exhale. Twist from the belly, not from the neck.'),
          (52, 'Unwind, and swing the legs to the right side. Twist to the left. Right hand to the left knee, left hand behind.'),
          (60, 'Grow tall on the inhale, and turn on the exhale.')],
         tip='Inhale lengthen, exhale turn.', fill=False)
    pose('Half lord of the fishes', 104, [hold(0, 'staff', 2.0), hold(4, 'matsyendra', 3.0), hold(52, 'staff', 1.5), hold(55, 'matsyendra_l', 3.0)],
         [(0.3, 'Unwind, and extend the legs.'),
          (2.7, 'Bend the right knee, and step the right foot outside the left thigh. Fold the left leg in.'),
          (8.5, 'Hug the right knee with the left arm, right hand behind you, and twist to the right.'),
          (14, 'Half lord of the fishes, Ardha Matsyendrasana.'),
          (17.5, 'Root down through both sit bones. Each inhale, grow taller. Each exhale, turn from the ribs.'),
          (52, 'Unwind and switch. Left foot outside the right thigh, right arm hugs the knee. Twist to the left.'),
          (59, 'Half lord of the fishes. Root down, grow tall.')],
         tip='Root down, grow tall.', fill=False)
    # ================= 08 HIPS & FORWARD FOLDS =================
    section('Hips & folds')
    pose('Butterfly', 72, [hold(0, 'butterfly', 2.4)],
         [(0.3, 'Unwind, and bring the soles of the feet together, knees falling open.'), (5, 'Butterfly, Baddha Konasana.'),
          (8, 'Hold the feet and lengthen the spine. You can stay upright, or slowly fold forward. Let gravity open the hips.')],
         tip='Soles together, knees fall open.')
    for side in ('r', 'l'):
        s, o, m = ('right', 'left', '') if side == 'r' else ('left', 'right', '_m')
        pose('Pigeon prep', 56, [hold(0, 'table', 1.6), hold(4, 'pigeon' + m, 2.6)],
             [(0.3, ('Come onto your hands and knees. ' if side == 'r' else 'Come to tabletop. ') +
                    f'Slide your {s} knee forward behind the {s} wrist, and the {s} foot toward the {o} wrist. Extend your {o} leg straight back.'),
              (12, 'Pigeon prep. Square the hips, and flex the front foot to protect the knee.'),
              (18, f'If the {s} hip lifts, slide a block under it. Lift through the chest, fingertips on the floor.')],
             tip='Front shin across the mat. Block under the hip if needed.')
        pose('King pigeon', 48, [hold(0, 'kingpigeon' + m, 2.6)],
             [(0.3, f"If it's available, bend the back knee, and reach back with the {o} hand to hold the foot, or loop a strap around it."),
              (8, 'King pigeon, Eka Pada Raja Kapotasana. Lift the chest, and keep the hips square.'),
              (14, 'This is the peak of our practice. Stay with the breath, smooth and easy.')],
             tip='Hold the foot, or loop a strap around it.')
        pose('Full king pigeon', 40, [hold(0, 'kingpigeon_full' + m, 3.0)],
             [(0.3, 'If you have a regular backbend practice, take both hands overhead to the foot, drawing it toward the head. Otherwise, stay where you are.'),
              (10, 'Full king pigeon. Only go as far as the breath stays smooth and long.')],
             tip='Only as far as the breath stays smooth.')
        pose('Sleeping swan', 88, [hold(0, 'pigeon' + m, 1.6), hold(4, 'pigeon_fold' + m, 3.0)],
             [(0.3, 'Slowly release the back foot. Walk the hands forward, and fold over the front shin.'),
              (6, f'Sleeping swan, Supta Kapotasana. Rest the forehead on the hands or the floor. Soften the hips, and let go of any effort. Breathe into the outer {s} hip.')],
             tip='Release all effort.')
    pose('Staff pose', 24, [hold(0, 'staff', 3.0)],
         [(0.3, 'Slowly come out, and come to sit with both legs long in front of you. Staff pose, Dandasana.')],
         tip='Legs long, feet flexed. Sit tall.')
    pose('Seated forward fold', 88, [hold(0, 'staff', 1.0), hold(3, 'seatfold', 3.0)],
         [(0.3, 'Inhale, reach the arms up. Exhale, fold forward over the legs.'), (5, 'Seated forward fold, Paschimottanasana.'),
          (8.5, 'Lead with the chest, not the head. Bend the knees if the back rounds. Hold the shins, ankles or feet, and breathe into the back of the body.')],
         tip='Lead with the chest. Bend the knees if the back rounds.')
    # ================= 09 CLOSING =================
    section('Closing')
    pose('Reclined butterfly', 88, [hold(0, 'supta_butterfly', 3.0)],
         [(0.3, 'Slowly roll down onto your back. Bring the soles of the feet together, and let the knees open wide.'),
          (7, 'Reclined butterfly, Supta Baddha Konasana. Let the floor hold you. Soft belly, slow breath.')],
         tip='Soles together, knees wide. Soft belly.')
    pose('Happy baby', 56, [hold(0, 'happybaby', 2.4)],
         [(0.3, 'Draw the knees toward the armpits, and hold the outer edges of the feet.'),
          (5, 'Happy baby, Ananda Balasana. Feet press up into the hands, hands draw down. Rock side to side if it feels good.')],
         tip='Hold the outer feet. Rock side to side.')
    pose('Knees to chest', 48, [hold(0, 'kneeschest', 2.0)],
         [(0.3, 'Hug both knees into the chest. Knees to chest, Apanasana. Gently rock, and massage the lower back.')],
         tip='Hug both knees in. Gently rock.')
    seg('Savasana', 248, [hold(0, 'savasana', 3.0)],
        [(0.3, 'Release the legs long, and let the arms rest away from the body, palms facing up. Close your eyes.'),
         (8, 'Final rest, Savasana.'),
         (12, 'Let go of controlling the breath. Let the whole body be heavy, and completely supported. Rest.')],
        tip='Palms up. Let go of the breath.', beeps=False)
    seg('Move slowly', 16, [hold(0, 'savasana', 1.0), hold(9, 'kneeschest', 3.0)],
        [(0.3, "Begin to deepen the breath. Wiggle the fingers and the toes. Hug the knees in, roll onto your right side, and when you're ready, press yourself up to sit.")],
        tip='Move slowly.', beeps=False)
    seg('Closing', 24, [hold(0, 'seat_heart', 3.0)],
        [(0.3, 'Bring the hands together at the heart. Thank you for practicing with me today. Namaste.')],
        tip='Thank you for practicing.', beeps=False)
