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

POSES = S
