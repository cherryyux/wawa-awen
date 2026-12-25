"""Pose library. Side view: face=+1 means facing right. Angles: deg CCW from +x, y up."""

LEGS_STAND = dict(th1=-90, sh1=-90, ft1=0, th2=-90, sh2=-90, ft2=0)

def P(**kw):
    return kw

def mirror(p):
    q = dict(p)
    for k in ['t', 'h', 'ua1', 'fa1', 'ua2', 'fa2', 'th1', 'sh1', 'ft1', 'th2', 'sh2', 'ft2', 'hd1', 'hd2']:
        if k in q:
            q[k] = 180 - q[k]
    q['face'] = -q.get('face', 1)
    if q.get('view') == 'front':
        q = swap_sides(q)
    q['spine'] = q.get('spine', 0)
    return q

def swap_sides(p):
    q = dict(p)
    for a, b in [('ua1', 'ua2'), ('fa1', 'fa2'), ('hd1', 'hd2'), ('th1', 'th2'), ('sh1', 'sh2'), ('ft1', 'ft2')]:
        if a in p or b in p:
            if a in p: q[b] = p[a]
            else: q.pop(b, None)
            if b in p: q[a] = p[b]
            else: q.pop(a, None)
    Ls = {}
    for k, v in p.get('Ls', {}).items():
        k2 = k.replace('1', '#').replace('2', '1').replace('#', '2')
        Ls[k2] = v
    q['Ls'] = Ls
    return q

def swap_legs(p):
    q = dict(p)
    for a, b in [('th1', 'th2'), ('sh1', 'sh2'), ('ft1', 'ft2')]:
        q[a], q[b] = p[b], p[a]
    return q

def mod(p, **kw):
    q = dict(p); q.update(kw); return q

S = {}
# ---------------- standing, side view ----------------
S['mountain'] = P(t=90, h=90, ua1=-87, fa1=-86, ua2=-93, fa2=-92, **LEGS_STAND)
S['heart'] = P(t=90, h=90, ua1=-120, fa1=60, hd1=80, ua2=-115, fa2=55, hd2=80, **LEGS_STAND)
S['arms_up'] = P(t=92, h=96, ua1=96, fa1=94, ua2=99, fa2=97, **LEGS_STAND)
S['fold'] = P(t=-62, h=-76, spine=0.03, ua1=-95, fa1=-150, hd1=-175, ua2=-97, fa2=-152, hd2=-176, **LEGS_STAND)
S['halflift'] = P(t=8, h=12, ua1=-118, fa1=-128, ua2=-120, fa2=-130, **LEGS_STAND)
S['plank'] = P(t=22, h=24, ua1=-90, fa1=-90, hd1=0, ua2=-91, fa2=-91, hd2=0,
               th1=202, sh1=202, ft1=-62, th2=202, sh2=202, ft2=-62)
S['chaturanga'] = P(t=11, h=14, ua1=196, fa1=-88, hd1=0, ua2=196, fa2=-89, hd2=0,
                    th1=191, sh1=191, ft1=-68, th2=191, sh2=191, ft2=-68)
S['updog'] = P(t=62, h=78, spine=-0.06, ua1=-90, fa1=-90, hd1=0, ua2=-91, fa2=-91, hd2=0,
               th1=184, sh1=181, ft1=180, th2=184, sh2=181, ft2=180)
S['downdog'] = P(t=-47, h=-62, ua1=-47, fa1=-47, hd1=0, ua2=-48, fa2=-48, hd2=0,
                 th1=-117, sh1=-117, ft1=0, th2=-117, sh2=-117, ft2=0)
S['downdog_pedal'] = mod(S['downdog'], th1=-100, sh1=-140, ft1=-55)
S['table'] = P(t=9, h=12, ua1=-90, fa1=-90, hd1=0, ua2=-91, fa2=-91, hd2=0,
               th1=-90, sh1=180, ft1=180, th2=-91, sh2=180, ft2=180)
S['cow'] = mod(S['table'], spine=-0.07, h=40)
S['cat'] = mod(S['table'], spine=0.09, h=-60)
S['birddog'] = mod(S['table'], ua1=10, fa1=10, hd1=10, th2=186, sh2=186, ft2=186)
S['birddog2'] = mod(S['table'], ua2=10, fa2=10, hd2=10, th1=186, sh1=186, ft1=186)
S['child'] = P(t=-12, h=-35, spine=0.06, ua1=-8, fa1=-2, hd1=0, ua2=-9, fa2=-3, hd2=0,
               th1=-38, sh1=180, ft1=180, th2=-39, sh2=180, ft2=180)
S['lowlunge'] = P(t=93, h=97, ua1=95, fa1=94, ua2=98, fa2=96,
                  th1=-2, sh1=-100, ft1=0, th2=-112, sh2=180, ft2=180)
S['crescent'] = P(t=92, h=95, ua1=95, fa1=94, ua2=98, fa2=96,
                  th1=-25, sh1=-95, ft1=0, th2=-140, sh2=-140, ft2=-55)
S['warrior1'] = P(t=92, h=95, ua1=95, fa1=94, ua2=98, fa2=96,
                  th1=-25, sh1=-95, ft1=0, th2=-133, sh2=-133, ft2=-12)
S['warrior1_l'] = swap_legs(S['warrior1'])
# sun B: right foot steps between the hands (back heel up), then the back heel grounds before rising to warrior one
S['lunge_hands'] = P(t=10, h=-5, spine=0.02, ua1=-86, fa1=-88, hd1=0, ua2=-90, fa2=-90, hd2=0,
                     th1=-10, sh1=-95, ft1=0, th2=-145, sh2=-145, ft2=-50)
S['lunge_hands_l'] = swap_legs(S['lunge_hands'])
S['w1_prep'] = P(t=55, h=48, ua1=-92, fa1=-96, ua2=-95, fa2=-99,
                 th1=-25, sh1=-95, ft1=0, th2=-133, sh2=-133, ft2=-12)
S['w1_prep_l'] = swap_legs(S['w1_prep'])
# seated with legs straight (Dandasana) for ankle circles: flexed, halfway, pointed
S['staff'] = P(t=95, h=88, ua1=-100, fa1=-100, ua2=-102, fa2=-102, th1=0, sh1=0, ft1=85, th2=-1, sh2=-1, ft2=83)
S['staff_mid'] = mod(S['staff'], ft1=50, ft2=48)
S['staff_point'] = mod(S['staff'], ft1=15, ft2=13)
S['kneedrive'] = P(t=88, h=90, ua1=-125, fa1=-70, ua2=-55, fa2=10,
                   th1=-90, sh1=-90, ft1=0, th2=12, sh2=-92, ft2=-15)
S['crescent_run'] = mod(S['crescent'], ua1=-60, fa1=0, ua2=-125, fa2=-75)
S['chair'] = P(t=60, h=66, ua1=66, fa1=66, ua2=68, fa2=68,
               th1=-28, sh1=-106, ft1=0, th2=-29, sh2=-107, ft2=0)
S['chair_low'] = mod(S['chair'], t=52, h=58, ua1=58, fa1=58, ua2=60, fa2=60, th1=-12, sh1=-112, th2=-13, sh2=-113)
S['chair_jump'] = P(t=86, h=90, ua1=102, fa1=100, ua2=104, fa2=102,
                    th1=-78, sh1=-98, ft1=-55, th2=-80, sh2=-100, ft2=-57, lift=0.22)
S['rise_toes'] = P(t=90, h=95, ua1=96, fa1=94, ua2=99, fa2=97, th1=-90, sh1=-90, ft1=-52, th2=-90, sh2=-90, ft2=-52)
S['mclimb1'] = mod(S['plank'], th1=-35, sh1=-128, ft1=-80)
S['mclimb2'] = mod(S['plank'], th2=-35, sh2=-128, ft2=-80)
S['kp_up'] = P(t=36, h=38, ua1=-90, fa1=-90, hd1=0, ua2=-91, fa2=-91, hd2=0,
               th1=216, sh1=178, ft1=160, th2=217, sh2=179, ft2=161)
S['kp_down'] = P(t=16, h=18, ua1=200, fa1=-86, hd1=0, ua2=200, fa2=-87, hd2=0,
                 th1=196, sh1=178, ft1=160, th2=197, sh2=179, ft2=161)
# easier variants for the lower levels
S['cobra'] = P(t=28, h=42, spine=-0.04, ua1=-150, fa1=-23, hd1=0, ua2=-151, fa2=-24, hd2=0,
               th1=182, sh1=181, ft1=180, th2=182, sh2=181, ft2=180)
S['fplank_knee'] = P(t=12, h=14, ua1=-90, fa1=0, hd1=0, ua2=-91, fa2=-1, hd2=0,
                     th1=206, sh1=178, ft1=160, th2=207, sh2=179, ft2=161)
S['boat'] = P(t=118, h=105, ua1=4, fa1=4, ua2=6, fa2=6,
              th1=44, sh1=44, ft1=44, th2=45, sh2=45, ft2=45)
# side view, hands on knees: knees bend and straighten (knee circles)
S['qg_knees'] = P(t=58, h=45, ua1=-78, fa1=-92, ua2=-80, fa2=-94, th1=-62, sh1=-104, ft1=0, th2=-64, sh2=-106, ft2=-2)
S['qg_knees2'] = P(t=64, h=52, ua1=-82, fa1=-88, ua2=-84, fa2=-90, th1=-76, sh1=-96, ft1=0, th2=-78, sh2=-98, ft2=-2)
# standing on one leg, the other foot lifted: ankle circles
S['qg_ankle'] = P(t=90, h=90, ua1=-60, fa1=-110, ua2=-62, fa2=-112, th1=-35, sh1=-98, ft1=-30, th2=-90, sh2=-90, ft2=0)
S['qg_ankle2'] = mod(S['qg_ankle'], ft1=5)
S['qg_ankle3'] = mod(S['qg_ankle'], ft1=-70)
S['qg_ankle_l'] = swap_legs(S['qg_ankle'])
S['qg_ankle2_l'] = swap_legs(S['qg_ankle2'])
S['qg_ankle3_l'] = swap_legs(S['qg_ankle3'])
# Malasana: deep squat, heels down, palms together, elbows inside the knees
S['malasana'] = P(t=80, h=84, ua1=-47, fa1=150, hd1=100, ua2=-49, fa2=148, hd2=100,
                  th1=20, sh1=-105, ft1=0, th2=18, sh2=-107, ft2=-2, Ls=dict(fa1=0.65, fa2=0.65))
S['boat_knees'] = mod(S['boat'], th1=52, sh1=2, ft1=10, th2=53, sh2=3, ft2=11)
S['fplank'] = P(t=12, h=14, ua1=-90, fa1=0, hd1=0, ua2=-91, fa2=-1, hd2=0,
                th1=192, sh1=192, ft1=-64, th2=192, sh2=192, ft2=-64)
S['dolphin'] = P(t=-55, h=-70, ua1=-90, fa1=0, hd1=0, ua2=-91, fa2=-1, hd2=0,
                 th1=-123, sh1=-123, ft1=-15, th2=-123, sh2=-123, ft2=-15)
# supine side view (head to the right)
SUP = dict(face=-1)
S['deadbug'] = P(t=0, h=4, ua1=90, fa1=90, hd1=90, ua2=91, fa2=91, hd2=91,
                 th1=90, sh1=180, ft1=180, th2=91, sh2=181, ft2=181, **SUP)
S['deadbug_a'] = mod(S['deadbug'], ua1=12, fa1=10, hd1=10, th2=174, sh2=174, ft2=174)
S['deadbug_b'] = mod(S['deadbug'], ua2=12, fa2=10, hd2=10, th1=174, sh1=174, ft1=174)
S['kneeschest'] = P(t=0, h=8, ua1=62, fa1=150, ua2=64, fa2=152,
                    th1=58, sh1=188, ft1=150, th2=60, sh2=190, ft2=152, **SUP)
S['revtable'] = P(t=176, h=178, face=1, ua1=-90, fa1=-90, hd1=0, ua2=-91, fa2=-91, hd2=0,
                  th1=-8, sh1=-90, ft1=0, th2=-9, sh2=-91, ft2=0)
S['revtable_dip'] = P(t=170, h=172, face=1, ua1=-122, fa1=-62, hd1=0, ua2=-123, fa2=-63, hd2=0,
                      th1=-22, sh1=-86, ft1=0, th2=-23, sh2=-87, ft2=0)
S['revtable_open'] = mod(S['revtable'], h=225)
S['pigeon'] = P(t=86, h=88, ua1=-93, fa1=-93, hd1=0, ua2=-94, fa2=-94, hd2=0,
                th1=-12, sh1=205, ft1=205, th2=181, sh2=180, ft2=180, Ls=dict(sh1=0.5, ft1=0.5))
S['pigeon_fold'] = mod(S['pigeon'], t=12, h=0, spine=0.03, ua1=-5, fa1=-2, ua2=-6, fa2=-3)
S['seatfold'] = P(t=26, h=14, spine=0.04, ua1=4, fa1=0, hd1=0, ua2=5, fa2=1, hd2=0,
                  th1=0, sh1=0, ft1=86, th2=1, sh2=1, ft2=87)

# ---------------- front view ----------------
F = dict(view='front')
CROSS = dict(th1=-14, sh1=196, ft1=200, th2=194, sh2=-16, ft2=-20, Ls=dict(ft1=0.6, ft2=0.6))
def seat(**kw):
    d = dict(F); d.update(t=90, h=90); d.update(CROSS); d.update(kw)
    if 'Ls' in kw:
        L2 = dict(CROSS['Ls']); L2.update(kw['Ls']); d['Ls'] = L2
    return d
S['seat'] = seat(ua1=-62, fa1=-22, ua2=-118, fa2=-158)
S['seat_heart'] = seat(ua1=-112, fa1=128, hd1=95, ua2=-68, fa2=52, hd2=85)
S['seat_shrug'] = mod(S['seat'], shrug=0.05, ua1=-56, ua2=-124)
S['seat_sh_up'] = mod(S['seat'], shrug=0.06, ua1=-60, ua2=-120)
S['seat_sh_fwd'] = mod(S['seat'], ua1=-72, fa1=-40, ua2=-108, fa2=-140)   # shoulders roll in and forward
S['seat_sh_back'] = mod(S['seat'], ua1=-52, fa1=-14, ua2=-128, fa2=-166)  # shoulders roll back, chest opens
S['seat_tilt_r'] = mod(S['seat'], h=70)
S['seat_tilt_l'] = mod(S['seat'], h=110)
S['seat_out'] = seat(ua1=0, fa1=0, ua2=180, fa2=180)
S['seat_out_hi'] = seat(ua1=5, fa1=5, ua2=175, fa2=175)
S['seat_out_lo'] = seat(ua1=-5, fa1=-5, ua2=185, fa2=185)
S['seat_front'] = seat(ua1=-25, fa1=-25, ua2=205, fa2=205, Ls=dict(ua1=0.32, fa1=0.32, ua2=0.32, fa2=0.32, hd1=0.6, hd2=0.6))
S['seat_up'] = seat(ua1=88, fa1=88, ua2=92, fa2=92)
S['seat_squeeze'] = seat(ua1=-55, fa1=-20, ua2=235, fa2=200, Ls=dict(ua1=0.6, fa1=0.35, ua2=0.6, fa2=0.35, hd1=0.6, hd2=0.6))
S['seat_cactus'] = seat(ua1=0, fa1=90, ua2=180, fa2=90)
# wrist circles: arms reach forward, hands trace up, out, down, in
_WR = dict(ua1=-25, fa1=-25, ua2=205, fa2=205, Ls=dict(ua1=0.32, fa1=0.32, ua2=0.32, fa2=0.32, hd1=1.0, hd2=1.0))
S['seat_wr_up'] = seat(hd1=80, hd2=100, **_WR)
S['seat_wr_out'] = seat(hd1=-5, hd2=185, **_WR)
S['seat_wr_down'] = seat(hd1=-80, hd2=260, **_WR)
S['seat_wr_in'] = seat(hd1=175, hd2=5, **_WR)
S['seat_cactus_hi'] = seat(ua1=8, fa1=95, ua2=172, fa2=85)
S['seat_cactus_fwd'] = seat(ua1=0, fa1=-55, ua2=180, fa2=235, Ls=dict(fa1=0.4, fa2=0.4, hd1=0.6, hd2=0.6))
S['seat_elbows_in'] = seat(ua1=150, fa1=90, ua2=30, fa2=90, Ls=dict(ua1=0.55, ua2=0.55))
S['seat_elbows_in_hi'] = seat(ua1=140, fa1=92, ua2=40, fa2=88, Ls=dict(ua1=0.55, ua2=0.55))

def stand(**kw):
    d = dict(F); d.update(t=90, h=90, th1=-88, sh1=-90, ft1=-30, th2=-92, sh2=-90, ft2=210); d.update(kw); return d
S['stand_front'] = stand(ua1=-82, fa1=-84, ua2=-98, fa2=-96)
S['stand_up'] = stand(ua1=88, fa1=88, ua2=92, fa2=92)
S['stand_out'] = stand(ua1=0, fa1=0, ua2=180, fa2=180)
S['stand_out_hi'] = stand(ua1=6, fa1=6, ua2=174, fa2=174)
S['stand_out_lo'] = stand(ua1=-6, fa1=-6, ua2=186, fa2=186)
S['sidebend_l'] = stand(t=100, h=106, ua1=118, fa1=140, ua2=126, fa2=152)
# ---- qi gong loosening (warm-up): shake, tap, swing the arms, circle the joints, then Malasana ----
S['qg_soft'] = stand(ua1=-80, fa1=-82, ua2=-100, fa2=-98, Ls=dict(th1=0.95, th2=0.95))
S['qg_bounce'] = stand(ua1=-72, fa1=-66, ua2=-108, fa2=-114, Ls=dict(th1=0.88, sh1=0.97, th2=0.88, sh2=0.97))
S['qg_tap_a'] = stand(ua1=-45, fa1=-45, ua2=-30, fa2=13)            # one hand taps the other arm
S['qg_tap_a2'] = stand(ua1=-45, fa1=-45, ua2=-22, fa2=28)
S['qg_tap_b'] = mirror(S['qg_tap_a'])
S['qg_tap_b2'] = mirror(S['qg_tap_a2'])
S['qg_hips'] = stand(ua1=-55, fa1=-125, ua2=-125, fa2=-55)          # hands on the hips / lower back
S['qg_hips2'] = stand(ua1=-50, fa1=-118, ua2=-130, fa2=-62)
S['qg_swing_r'] = stand(t=92, h=94, ua1=-18, fa1=-8, ua2=-35, fa2=-12)  # arms swing round the waist
S['qg_swing_l'] = mirror(S['qg_swing_r'])
S['qg_neck_r'] = mod(S['stand_front'], h=72)
S['qg_neck_l'] = mod(S['stand_front'], h=108)
S['qg_sh_up'] = mod(S['stand_front'], shrug=0.06, ua1=-78, ua2=-102)
_QW = dict(ua1=-25, fa1=-25, ua2=205, fa2=205, Ls=dict(ua1=0.32, fa1=0.32, ua2=0.32, fa2=0.32, hd1=1.0, hd2=1.0))
S['qg_wr_up'] = stand(hd1=80, hd2=100, **_QW)
S['qg_wr_out'] = stand(hd1=-5, hd2=185, **_QW)
S['qg_wr_down'] = stand(hd1=-80, hd2=260, **_QW)
S['qg_wr_in'] = stand(hd1=175, hd2=5, **_QW)
S['qg_hipc'] = dict(S['qg_hips'])   # same pose, used for hip circles (no tapping name)
S['qg_hip_r'] = stand(t=97, h=94, ua1=-55, fa1=-125, ua2=-125, fa2=-55, th1=-84, th2=-89)
S['qg_hip_l'] = mirror(S['qg_hip_r'])
S['sidebend_r'] = mirror(S['sidebend_l'])
S['crossbody'] = stand(ua1=184, fa1=184, ua2=-75, fa2=40, Ls=dict(ua2=0.9, fa2=0.8))
S['crossbody_l'] = mirror(S['crossbody'])
S['triceps'] = stand(ua1=100, fa1=-95, ua2=85, fa2=40, Ls=dict(fa2=0.8))
S['triceps_l'] = mirror(S['triceps'])

# kneeling side kick (front view)
KNEEL = dict(th2=-90, sh2=-90, ft2=-90, Ls=dict(sh2=0.22, ft2=0.3))
S['kneel_side'] = dict(F, t=90, h=90, ua1=0, fa1=0, ua2=180, fa2=180, th1=-12, sh1=-12, ft1=-12, **KNEEL)
S['kneel_kick'] = dict(F, t=128, h=118, ua1=60, fa1=72, ua2=-110, fa2=-108, hd2=180,
                       th1=24, sh1=24, ft1=24, **KNEEL)
S['kneel_hold'] = dict(F, t=128, h=118, ua1=-42, fa1=-170, hd1=-150, ua2=-110, fa2=-108, hd2=180,
                       th1=22, sh1=22, ft1=40, Ls=dict(sh2=0.22, ft2=0.3, ua1=0.9, fa1=0.75),
                       **{k: v for k, v in KNEEL.items() if k != 'Ls'})
S['kneel_hold_hi'] = mod(S['kneel_hold'], th1=30, sh1=30)

# side-lying (front view, head to the left, limb 1 = top)
LIE = dict(F, t=180, h=174)
S['lie_inner'] = dict(LIE, ua1=-8, fa1=-8, ua2=180, fa2=180, hd2=180,
                      th1=52, sh1=-78, ft1=-20, th2=-3, sh2=-3, ft2=80, Ls=dict(ft2=0.5))
S['lie_inner_up'] = mod(S['lie_inner'], th2=12, sh2=12, ft2=95)
S['lie_inner_hi'] = mod(S['lie_inner'], th2=17, sh2=17, ft2=100)
S['lie_base'] = dict(LIE, ua1=-8, fa1=-8, ua2=180, fa2=180, hd2=180,
                     th1=2, sh1=2, ft1=10, th2=-2, sh2=-2, ft2=-8)
S['lie_kick'] = mod(S['lie_base'], th1=58, sh1=58, ft1=62)
S['lie2_base'] = dict(LIE, ua1=-20, fa1=-70, hd1=0, ua2=180, fa2=180, hd2=180,
                      th1=2, sh1=2, ft1=10, th2=-2, sh2=-2, ft2=-8)
S['lie2_kick'] = mod(S['lie2_base'], th1=46, sh1=46, ft1=50)
S['lie2_tap'] = mod(S['lie2_base'], th1=22, sh1=22, ft1=26, th2=18, sh2=18, ft2=14)
S['lie_glute_dn'] = dict(LIE, ua1=88, fa1=90, ua2=180, fa2=180, hd2=180,
                         th1=-15, sh1=-15, ft1=-18, th2=-8, sh2=184, ft2=184, Ls=dict(th2=0.75, sh2=0.75))
S['lie_glute_up'] = mod(S['lie_glute_dn'], th1=4, sh1=4, ft1=4)

# side plank (front view)
S['sideplank'] = dict(F, t=24, h=28, ua1=-90, fa1=-90, hd1=0, ua2=90, fa2=90,
                      th1=204, sh1=204, ft1=114, th2=204, sh2=204, ft2=114)
S['sideplank_l'] = mirror(S['sideplank'])
S['sideplank_knee'] = dict(F, t=29, h=32, ua1=-90, fa1=-90, hd1=0, ua2=90, fa2=90,
                           th1=225, sh1=185, ft1=180, th2=225, sh2=185, ft2=180, Ls=dict(sh1=0.35, sh2=0.35, ft1=0.5, ft2=0.5))
S['sideplank_knee_l'] = mirror(S['sideplank_knee'])

# top view (lying, seen from above)
TOP = dict(F, top=True, t=180, h=180)
S['savasana'] = dict(TOP, ua1=16, fa1=12, hd1=10, ua2=-16, fa2=-12, hd2=-10,
                     th1=4, sh1=3, ft1=40, th2=-4, sh2=-3, ft2=-40, Ls=dict(ft1=0.7, ft2=0.7))
S['twist'] = dict(TOP, h=170, ua1=90, fa1=90, ua2=-90, fa2=-90,
                  th1=-78, sh1=-4, ft1=-10, th2=-96, sh2=6, ft2=0, Ls=dict(ft1=0.6, ft2=0.6))
S['twist_l'] = dict(TOP, h=190, ua1=90, fa1=90, ua2=-90, fa2=-90,
                    th1=96, sh1=-6, ft1=0, th2=78, sh2=4, ft2=10, Ls=dict(ft1=0.6, ft2=0.6))

# ================= King Pigeon series (Maya's yoga class) =================
# front view, wide stances (leg 2 is the bent / front leg; mirror() gives the other side)
S['stand_wide'] = stand(th1=-66, sh1=-66, ft1=-20, th2=-114, sh2=-114, ft2=200, ua1=-55, fa1=-125, ua2=-125, fa2=-55)
S['warrior2'] = stand(ua1=0, fa1=0, ua2=180, fa2=180, th1=-52, sh1=-52, ft1=-15, th2=-145, sh2=-90, ft2=180)
S['sideangle'] = stand(t=148, h=140, ua1=132, fa1=138, ua2=-100, fa2=-35, th1=-50, sh1=-50, ft1=-15, th2=-155, sh2=-90, ft2=180)
S['revwarrior'] = stand(t=66, h=76, spine=-0.03, ua1=-72, fa1=-82, ua2=96, fa2=102, th1=-52, sh1=-52, ft1=-15, th2=-145, sh2=-90, ft2=180)
S['triangle'] = stand(t=170, h=160, ua1=86, fa1=86, ua2=-96, fa2=-96, th1=-56, sh1=-56, ft1=-15, th2=-124, sh2=-124, ft2=180)
S['goddess'] = stand(ua1=0, fa1=90, ua2=180, fa2=90, th1=-30, sh1=-90, ft1=-10, th2=-150, sh2=-90, ft2=190)
S['prasarita'] = P(t=-72, h=-86, spine=0.03, ua1=-118, fa1=-18, hd1=0, ua2=-120, fa2=-20, hd2=0, **LEGS_STAND)   # side view fold, hands on the floor
S['halfmoon'] = dict(F, t=0, h=12, ua1=-90, fa1=-90, hd1=-90, ua2=90, fa2=90, th1=-90, sh1=-90, ft1=0, th2=180, sh2=180, ft2=90)
S['revhalfmoon'] = mod(S['halfmoon'], h=-8, ua1=90, fa1=90, hd1=90, ua2=-90, fa2=-90, hd2=-90)
S['tree'] = stand(ua1=-115, fa1=125, ua2=-65, fa2=55, th1=-90, sh1=-90, ft1=-30, th2=-140, sh2=-5, ft2=80, Ls=dict(ft2=0.6))
S['butterfly'] = seat(ua1=-72, fa1=-112, ua2=-108, fa2=-68, th1=-22, sh1=194, ft1=180, th2=202, sh2=-14, ft2=0)
for k in ['warrior2', 'sideangle', 'revwarrior', 'triangle', 'halfmoon', 'revhalfmoon', 'tree']:
    S[k + '_l'] = mirror(S[k])
# side view
S['warrior3'] = P(t=-2, h=2, ua1=-4, fa1=-2, hd1=0, ua2=-3, fa2=-1, hd2=0, th1=-90, sh1=-90, ft1=0, th2=178, sh2=178, ft2=-88)
S['bigtoe'] = P(t=82, h=86, ua1=-118, fa1=-30, ua2=-28, fa2=-28, hd2=-10, th1=-90, sh1=-90, ft1=0, th2=48, sh2=-22, ft2=40)
S['standpigeon'] = P(t=60, h=70, ua1=-55, fa1=115, hd1=110, ua2=-57, fa2=113, hd2=110,
                     th1=-55, sh1=-112, ft1=0, th2=8, sh2=-150, ft2=-10, Ls=dict(sh2=0.55, ft2=0.6, fa1=0.65, fa2=0.65))
S['kneeltall'] = P(t=90, h=92, ua1=-115, fa1=-160, ua2=-117, fa2=-162, th1=-90, sh1=180, ft1=180, th2=-91, sh2=181, ft2=181)
S['camel'] = P(t=125, h=170, spine=-0.1, ua1=-125, fa1=-150, ua2=-127, fa2=-152, th1=-78, sh1=180, ft1=180, th2=-79, sh2=181, ft2=181)
S['vajrasana'] = P(t=90, h=92, ua1=-75, fa1=-15, hd1=0, ua2=-77, fa2=-17, hd2=0, th1=2, sh1=178, ft1=180, th2=3, sh2=179, ft2=181)
S['bharadvaja'] = P(t=90, h=62, ua1=-60, fa1=-20, hd1=0, ua2=-115, fa2=-110, hd2=-110,
                    th1=-5, sh1=185, ft1=185, th2=-6, sh2=186, ft2=186, Ls=dict(sh1=0.8, sh2=0.8))
S['matsyendra'] = P(t=92, h=68, ua1=-125, fa1=-120, ua2=-30, fa2=-80, th1=55, sh1=-95, ft1=0, th2=0, sh2=180, ft2=180,
                    Ls=dict(sh2=0.9))
S['kingpigeon'] = mod(S['pigeon'], t=80, h=96, spine=-0.04, ua2=195, fa2=188, hd2=170, sh2=95, ft2=95)
S['kingpigeon_full'] = mod(S['pigeon'], t=108, h=130, spine=-0.1, ua1=118, fa1=235, ua2=120, fa2=237, sh2=62, ft2=80)
S['happybaby'] = P(t=0, h=8, ua1=105, fa1=100, ua2=107, fa2=102, th1=40, sh1=90, ft1=0, th2=42, sh2=92, ft2=2, **SUP)
for k in ['warrior3', 'bigtoe', 'standpigeon', 'kingpigeon', 'kingpigeon_full']:
    S[k + '_l'] = swap_legs(S[k])
S['bharadvaja_l'] = dict(S['bharadvaja'], face=-1)
S['matsyendra_l'] = dict(S['matsyendra'], face=-1)
# top view (lying, seen from above): reclined butterfly
S['supta_butterfly'] = dict(TOP, ua1=16, fa1=12, hd1=10, ua2=-16, fa2=-12, hd2=-10,
                            th1=50, sh1=-60, ft1=-90, th2=-50, sh2=60, ft2=90, Ls=dict(ft1=0.6, ft2=0.6))

# ================= Qi gong warm-up and Paida, after the teacher's video (module 1, first 13 minutes) =================
import math as _m
_UA, _FA, _HD = .29, .25, .085
def _ik(sh, tgt, la, lb, out):
    """upper/forearm angles that put the wrist at tgt; out(elbow) -> score, the higher wins (elbow placement)"""
    dx, dy = tgt[0] - sh[0], tgt[1] - sh[1]
    d = min(_m.hypot(dx, dy), la + lb - 1e-4)
    th = _m.degrees(_m.atan2(dy, dx))
    al = _m.degrees(_m.acos(max(-1, min(1, (la * la + d * d - lb * lb) / (2 * la * d)))))
    best = None
    for s in (1, -1):
        ua = th + s * al
        e = (sh[0] + la * _m.cos(_m.radians(ua)), sh[1] + la * _m.sin(_m.radians(ua)))
        fa = _m.degrees(_m.atan2(tgt[1] - e[1], tgt[0] - e[0]))
        sc = out(e)
        if best is None or sc > best[0]: best = (sc, round(ua, 1), round(fa, 1))
    return best[1], best[2]
SH = {'1': (0.165, 0.47), '2': (-0.165, 0.47)}     # front view, upright: '1' is on the screen's right
def farm(s, tip, hd, out='side', Ls=None):
    """front-view arm whose fingertips touch tip, hand pointing hd degrees"""
    k = (Ls or {}).get('ua' + s, 1), (Ls or {}).get('fa' + s, 1)
    w = (tip[0] - _HD * _m.cos(_m.radians(hd)), tip[1] - _HD * _m.sin(_m.radians(hd)))
    sx = SH[s][0]
    score = {'side': lambda e: abs(e[0]) * (1 if e[0] * sx > 0 else -1), 'down': lambda e: -e[1], 'up': lambda e: e[1]}[out]
    ua, fa = _ik(SH[s], w, _UA * k[0], _FA * k[1], score)
    return {'ua' + s: ua, 'fa' + s: fa, 'hd' + s: hd}
def fpose(*arms, base=None, **kw):
    d = dict(base or S['qg_soft']); d.pop('hd1', None); d.pop('hd2', None)
    Ls = dict(d.get('Ls', {}))
    for a in arms:
        Ls.update(a.pop('Ls', {})); d.update(a)
    Ls.update(kw.pop('Ls', {})); d['Ls'] = Ls; d.update(kw)
    return d
_DOWN1, _DOWN2 = dict(ua1=-80, fa1=-82), dict(ua2=-100, fa2=-98)
# 1 stand and breathe: feet shoulder-width, knees soft, hands resting on the lower belly
S['qg_stand'] = dict(S['qg_soft'])
# 2 feet: weight rolls round the edges of the feet (right, front, left, back)
_SOFTL = dict(th1=0.95, th2=0.95)
S['qg_roll_r'] = stand(t=93, h=91, ua1=-78, fa1=-80, ua2=-98, fa2=-96, th1=-80, sh1=-92, ft1=-25, th2=-84, sh2=-94, ft2=215, Ls=_SOFTL)
S['qg_roll_f'] = stand(ua1=-80, fa1=-82, ua2=-100, fa2=-98, Ls=dict(th1=0.9, sh1=0.97, th2=0.9, sh2=0.97))
S['qg_roll_l'] = mirror(S['qg_roll_r'])
S['qg_roll_b'] = stand(ua1=-80, fa1=-82, ua2=-100, fa2=-98, Ls=dict(th1=1.0, th2=1.0))
# 3 twist and swing: back heel lifts and pivots, front hand taps under the collarbone, back hand the kidney
S['qg_twist_r'] = fpose(farm('2', (0.15, 0.5), 15, 'down'), t=91, h=97, ua1=-32, fa1=-60, hd1=-120,
                        th1=-88, sh1=-90, ft1=-30, th2=-80, sh2=-96, ft2=230, Ls=dict(th2=.97, sh2=.95, ft2=.35))
S['qg_twist_l'] = mirror(S['qg_twist_r'])
# 4 open the arms wide, then hug yourself and tap behind the shoulders, bouncing in the knees
_BOUNCE = dict(th1=0.9, sh1=0.97, th2=0.9, sh2=0.97)
S['qg_open'] = stand(ua1=-25, fa1=-28, ua2=205, fa2=208, Ls=_SOFTL)
S['qg_hug_a'] = fpose(farm('1', (-0.2, 0.47), 120, 'down'), farm('2', (0.2, 0.44), 60, 'down'), Ls=_BOUNCE)
S['qg_hug_b'] = mirror(S['qg_hug_a'])
# 5 arms swing up overhead and shake on the way down, knees keep bouncing
S['qg_shk_up'] = stand(ua1=70, fa1=95, hd1=60, ua2=110, fa2=85, hd2=120, Ls=_SOFTL)
S['qg_shk_mid'] = stand(ua1=10, fa1=-30, hd1=-70, ua2=170, fa2=210, hd2=250, Ls=_BOUNCE)
S['qg_shk_down'] = stand(ua1=-70, fa1=-75, hd1=-80, ua2=-110, fa2=-105, hd2=-100, Ls=_BOUNCE)

# 6 shoulder rolls, side view: forward, up, back, down
_SV = dict(t=90, h=90, th1=-88, sh1=-92, ft1=0, th2=-88, sh2=-92, ft2=0)
def _sv(**kw):
    d = dict(_SV); d.update(kw); return d
_ARM = {'f': (-76, -74), 'u': (-88, -88), 'b': (-104, -106), 'd': (-90, -91)}
_SHR = {'f': 0.0, 'u': 0.06, 'b': 0.02, 'd': -0.015}
for _a in 'fubd':
    S['qg_sh_' + _a] = _sv(ua1=_ARM[_a][0], fa1=_ARM[_a][1], ua2=_ARM[_a][0] - 1, fa2=_ARM[_a][1] - 1, shrug=_SHR[_a],
                           spine={'f': 0.025, 'u': 0, 'b': -0.02, 'd': 0}[_a])
# alternating: one shoulder forward while the other goes back
for _a, _b in [('f', 'b'), ('u', 'd'), ('b', 'f'), ('d', 'u')]:
    S[f'qg_sh_{_a}{_b}'] = _sv(ua1=_ARM[_a][0], fa1=_ARM[_a][1], ua2=_ARM[_b][0], fa2=_ARM[_b][1], shrug=0.03)
# 7 elbow circles, front view: elbows out, forearms circle (down, out, up, in)
_FA1 = {'d': -95, 'o': -15, 'u': 80, 'i': 168}
def _ec(a, b):
    return stand(ua1=-28, fa1=_FA1[a], hd1=_FA1[a], ua2=208, fa2=180 - _FA1[b], hd2=180 - _FA1[b], Ls=_SOFTL)
for _a, _b in [('d', 'd'), ('o', 'o'), ('u', 'u'), ('i', 'i'), ('d', 'u'), ('o', 'i'), ('u', 'd'), ('i', 'o')]:
    S[f'qg_ec_{_a}{_b}'] = _ec(_a, _b)
# 8 wrists: fingers interlaced in front of the chest, the hands roll in a circle
for _k, (_dx, _dy, _h) in enumerate([(0, .035, 90), (.035, 0, 0), (0, -.035, -90), (-.035, 0, 180)]):
    S[f'qg_wc{_k}'] = fpose(farm('1', (.012 + _dx, .43 + _dy), 180 + (_h - 90) * .5, 'down'),
                            farm('2', (-.012 + _dx, .43 + _dy), 0 + (_h - 90) * .5, 'down'))
# 9 reach forward, reach up, hold the back of the head and sway
S['qg_reach_fwd'] = _sv(ua1=3, fa1=1, hd1=4, ua2=1, fa2=-1, hd2=2)        # side view: arms reach straight forward
S['qg_reach_up'] = fpose(farm('1', (0.0, 1.03), 150, 'side'), farm('2', (0.0, 1.03), 30, 'side'), Ls=dict(th1=1, th2=1))
S['qg_head_hold'] = fpose(farm('1', (0.05, 0.76), 150, 'up'), farm('2', (-0.05, 0.76), 30, 'up'))
S['qg_sway_r'] = mod(S['qg_head_hold'], t=82, h=78)
S['qg_sway_l'] = mod(S['qg_head_hold'], t=98, h=102)
# 11 squat: palms together, then hands down to the floor; rise with the hands helping
S['malasana_floor'] = mod(S['malasana'], t=50, h=40, ua1=-95, fa1=-100, hd1=-40, ua2=-97, fa2=-102, hd2=-42,
                          Ls=dict(fa1=1, fa2=1))
S['qg_rise'] = P(t=-40, h=-55, spine=0.03, ua1=-100, fa1=-110, hd1=-140, ua2=-102, fa2=-112, hd2=-142,
                 th1=-75, sh1=-100, ft1=0, th2=-77, sh2=-102, ft2=0)
# 12-15 Paida on the head, face and chest: one hand taps, the other hangs
S['pd_crown'] = fpose(farm('2', (0.04, 0.83), -20, 'up'), _DOWN1)
S['pd_crown2'] = fpose(farm('2', (0.02, 0.88), -20, 'up'), _DOWN1)
S['pd_brow'] = fpose(farm('2', (-0.005, 0.735), 82, 'down'), _DOWN1)
S['pd_brow2'] = fpose(farm('2', (-0.03, 0.71), 82, 'down'), _DOWN1)
S['pd_chin'] = fpose(farm('2', (-0.005, 0.63), 72, 'down'), _DOWN1)
S['pd_chin2'] = fpose(farm('2', (-0.03, 0.605), 72, 'down'), _DOWN1)
S['pd_chest_a'] = fpose(farm('1', (0.005, 0.44), 185, 'side', Ls=dict(hd1=.6)), farm('2', (-0.07, 0.38), 60, 'down', Ls=dict(hd2=.6)),
                        Ls=dict(hd1=.6, hd2=.6))
S['pd_chest_b'] = mirror(S['pd_chest_a'])
# 16-17 Paida on the arms: the left arm reaches forward (palm up, then palm down), the right hand taps along it
_LA_UP = dict(ua1=-22, fa1=-14, hd1=-8, Ls=dict(ua1=.56, fa1=.56, hd1=.8))
_LA_DN = dict(ua1=-8, fa1=-4, hd1=-2, Ls=dict(ua1=.5, fa1=.5, hd1=.8))
def _along(arm, k):
    """point k/4 of the way from the shoulder to the palm of the reaching arm, a little above it"""
    L = arm['Ls']; s = (0.165, 0.47)
    e = (s[0] + _UA * L['ua1'] * _m.cos(_m.radians(arm['ua1'])), s[1] + _UA * L['ua1'] * _m.sin(_m.radians(arm['ua1'])))
    w = (e[0] + _FA * L['fa1'] * _m.cos(_m.radians(arm['fa1'])), e[1] + _FA * L['fa1'] * _m.sin(_m.radians(arm['fa1'])))
    pts = [s, ((s[0] + e[0]) / 2, (s[1] + e[1]) / 2), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w]
    return (pts[k][0], pts[k][1] + 0.035)
for _nm, _arm in [('pd_in', _LA_UP), ('pd_out', _LA_DN)]:
    for _k in range(5):
        S[f'{_nm}{_k}'] = fpose(farm('2', _along(_arm, _k), -35, 'down'), dict(_arm), Ls=dict(_arm['Ls']))
        S[f'{_nm}{_k}_m'] = mirror(S[f'{_nm}{_k}'])
# 18-19 Paida on the legs, side view: fold forward tapping down the front/inside, then the back/outside
def _sarm(t, tip, hd, fwd=True):
    sh = (0.47 * _m.cos(_m.radians(t)), 0.47 * _m.sin(_m.radians(t)))
    w = (tip[0] - _HD * _m.cos(_m.radians(hd)), tip[1] - _HD * _m.sin(_m.radians(hd)))
    ua, fa = _ik(sh, w, _UA, _FA, (lambda e: e[0]) if fwd else (lambda e: -e[0]))
    return dict(ua1=ua, fa1=fa, hd1=hd, ua2=ua - 1.5, fa2=fa - 1.5, hd2=hd - 1)
_KN = dict(th1=-84, sh1=-95, ft1=0, th2=-85, sh2=-96, ft2=-1)
for _nm, _t, _tip, _hd, _fwd in [('pd_lf0', 88, (0.11, 0.07), -100, True), ('pd_lf1', 55, (0.1, -0.2), -100, True),
                                  ('pd_lf2', 15, (0.11, -0.44), -95, True), ('pd_lf3', -40, (0.1, -0.7), -95, True),
                                  ('pd_lb0', 95, (-0.12, 0.24), -85, False), ('pd_lb1', 75, (-0.12, -0.03), -85, False),
                                  ('pd_lb2', 40, (-0.08, -0.28), -80, False), ('pd_lb3', -45, (-0.07, -0.6), -80, False)]:
    S[_nm] = dict(_KN, t=_t, h=_t - (8 if _t < 80 else 0), spine=0.02 if _t < 60 else 0, **_sarm(_t, _tip, _hd, _fwd))

POSES = S
