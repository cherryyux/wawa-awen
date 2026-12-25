"""Sanskrit pose names: screen labels per pose and voice cue rewrites."""
POSE_SK = {
 'mountain': 'Tadasana', 'stand_front': 'Tadasana', 'arms_up': 'Urdhva Hastasana', 'stand_up': 'Urdhva Hastasana',
 'fold': 'Uttanasana', 'halflift': 'Ardha Uttanasana', 'plank': 'Phalakasana', 'chaturanga': 'Chaturanga Dandasana',
 'updog': 'Urdhva Mukha Svanasana', 'downdog': 'Adho Mukha Svanasana', 'downdog_m': 'Adho Mukha Svanasana',
 'downdog_pedal': 'Adho Mukha Svanasana', 'downdog_pedal2': 'Adho Mukha Svanasana',
 'table': 'Bharmanasana', 'cow': 'Bitilasana', 'cat': 'Marjaryasana', 'birddog': 'Dandayamana Bharmanasana',
 'birddog2': 'Dandayamana Bharmanasana', 'child': 'Balasana', 'lowlunge': 'Anjaneyasana', 'lowlunge_l': 'Anjaneyasana',
 'crescent_run': 'Ashta Chandrasana', 'crescent_run_l': 'Ashta Chandrasana', 'warrior1': 'Virabhadrasana I',
 'warrior1_l': 'Virabhadrasana I', 'chair': 'Utkatasana', 'chair_low': 'Utkatasana', 'boat': 'Navasana',
 'fplank': 'Makara Adho Mukha Svanasana', 'dolphin': 'Ardha Pincha Mayurasana', 'sideplank': 'Vasisthasana',
 'sideplank_l': 'Vasisthasana', 'revtable': 'Ardha Purvottanasana', 'revtable_open': 'Ardha Purvottanasana',
 'revtable_dip': 'Ardha Purvottanasana', 'pigeon': 'Eka Pada Rajakapotasana', 'pigeon_m': 'Eka Pada Rajakapotasana',
 'pigeon_fold': 'Eka Pada Rajakapotasana', 'pigeon_fold_m': 'Eka Pada Rajakapotasana', 'seatfold': 'Paschimottanasana',
 'twist': 'Supta Matsyendrasana', 'twist_l': 'Supta Matsyendrasana', 'kneeschest': 'Apanasana', 'savasana': 'Savasana',
 'qg_soft': 'Dǒu dòng', 'qg_bounce': 'Dǒu dòng', 'qg_tap_a': 'Pāi dǎ', 'qg_tap_a2': 'Pāi dǎ', 'qg_tap_b': 'Pāi dǎ', 'qg_tap_b2': 'Pāi dǎ', 'qg_hips': 'Pāi dǎ', 'qg_hips2': 'Pāi dǎ', 'qg_swing_r': 'Shuǎi shǒu', 'qg_swing_l': 'Shuǎi shǒu', 'malasana': 'Malasana', 'cobra': 'Bhujangasana', 'fplank_knee': 'Makara Adho Mukha Svanasana', 'sideplank_knee': 'Vasisthasana', 'sideplank_knee_l': 'Vasisthasana', 'boat_knees': 'Navasana', 'seat': 'Sukhasana', 'seat_tilt_r': 'Sukhasana', 'seat_tilt_l': 'Sukhasana', 'seat_shrug': 'Sukhasana', 'seat_sh_up': 'Sukhasana', 'seat_sh_fwd': 'Sukhasana', 'seat_sh_back': 'Sukhasana', 'seat_wr_up': 'Sukhasana', 'seat_wr_out': 'Sukhasana', 'seat_wr_down': 'Sukhasana', 'seat_wr_in': 'Sukhasana', 'staff': 'Dandasana', 'staff_mid': 'Dandasana', 'staff_point': 'Dandasana', 'w1_prep': 'Virabhadrasana I', 'w1_prep_l': 'Virabhadrasana I',
 'sidebend_l': 'Indudalasana', 'sidebend_r': 'Indudalasana', 'rise_toes': 'Utkatasana',
}
# voice cue rewrites (old English -> English with Sanskrit), with Turkish captions
CUE = {
 "Come to a comfortable seat. Close your eyes and take a few slow, deep breaths.": ("Come to a comfortable seat, Sukhasana. Close your eyes and take a few slow, deep breaths.", "Rahat bir oturuşa gel, Sukhasana. Gözlerini kapat ve birkaç yavaş, derin nefes al."),
 "Come onto all fours. Wrists under shoulders, knees under hips.": ("Come onto all fours, Bharmanasana. Wrists under shoulders, knees under hips.", "Dört ayak pozisyonuna gel, Bharmanasana. Bilekler omuzların, dizler kalçanın altında."),
 "Reach one arm forward and the opposite leg back. Then switch sides. Slow and steady.": ("Bird dog, Dandayamana Bharmanasana. Reach one arm forward and the opposite leg back. Then switch sides.", "Kuş-köpek, Dandayamana Bharmanasana. Bir kolu öne, çapraz bacağı geriye uzat. Sonra taraf değiştir."),
 "Tuck your toes and lift your hips into downward dog.": ("Tuck your toes and lift your hips into downward dog, Adho Mukha Svanasana.", "Parmakları kıvır, kalçanı kaldır, aşağı bakan köpek, Adho Mukha Svanasana."),
 "Reach both arms up. Exhale, and bend to one side.": ("Side bends, Indudalasana. Reach both arms up.", "Yana eğilme, Indudalasana. İki kolu yukarı uzat."),
 "Step one foot back and lower the knee into a low lunge. Arms up, sink the hips.": ("Step one foot back and lower the knee into a low lunge, Anjaneyasana. Arms up, sink the hips.", "Bir ayağını geri at, dizi yere indir, alçak hamle, Anjaneyasana. Kollar yukarı, kalçayı bırak."),
 # slow sun salutation A
 "Inhale, sweep your arms up overhead.": ("Inhale, sweep your arms up. Urdhva Hastasana.", "Nefes al, kollarını yukarı süpür. Urdhva Hastasana."),
 "Round two. Inhale, sweep your arms up overhead.": ("Round two. Inhale, arms up. Urdhva Hastasana.", "İkinci tur. Nefes al, kollar yukarı. Urdhva Hastasana."),
 "Round three. Inhale, sweep your arms up overhead.": ("Round three. Inhale, arms up. Urdhva Hastasana.", "Üçüncü tur. Nefes al, kollar yukarı. Urdhva Hastasana."),
 "Last round. Inhale, sweep your arms up overhead.": ("Last round. Inhale, arms up. Urdhva Hastasana.", "Son tur. Nefes al, kollar yukarı. Urdhva Hastasana."),
 "Exhale, fold forward. Soft knees.": ("Exhale, fold forward. Uttanasana.", "Nefes ver, öne eğil. Uttanasana."),
 "Inhale, halfway lift. Long, flat back.": ("Inhale, halfway lift. Ardha Uttanasana.", "Nefes al, yarıya kalk. Ardha Uttanasana."),
 "Exhale, step back to plank. Shoulders over wrists.": ("Exhale, step back to plank. Phalakasana.", "Nefes ver, geri adım, plank. Phalakasana."),
 "Inhale in plank. Long from head to heels.": ("Inhale in Phalakasana. Long from head to heels.", "Phalakasana'da nefes al. Baştan topuklara uzun."),
 "Exhale, lower halfway down. Elbows hug in.": ("Exhale, Chaturanga Dandasana. Elbows hug in.", "Nefes ver, Chaturanga Dandasana. Dirsekler içeride."),
 "Inhale, upward dog. Open your chest.": ("Inhale, upward dog. Urdhva Mukha Svanasana.", "Nefes al, yukarı bakan köpek. Urdhva Mukha Svanasana."),
 "Exhale, downward dog. Stay here for a few breaths.": ("Exhale, Adho Mukha Svanasana. Stay for a few breaths.", "Nefes ver, Adho Mukha Svanasana. Birkaç nefes kal."),
 "Exhale, downward dog. Hips up and back.": ("Exhale, Adho Mukha Svanasana. Hips up and back.", "Nefes ver, Adho Mukha Svanasana. Kalça yukarı ve geri."),
 "Inhale, step forward. Halfway lift.": ("Inhale, step forward. Ardha Uttanasana.", "Nefes al, öne adım. Ardha Uttanasana."),
 "Exhale, fold. Let your head hang.": ("Exhale, Uttanasana. Let your head hang.", "Nefes ver, Uttanasana. Başını sarkıt."),
 "Inhale in downward dog. Lengthen your spine.": ("Inhale in Adho Mukha Svanasana. Lengthen your spine.", "Adho Mukha Svanasana'da nefes al. Omurganı uzat."),
 "Exhale, step forward. Fold.": ("Exhale, step forward. Uttanasana.", "Nefes ver, öne adım. Uttanasana."),
 "Inhale, rise all the way up. Arms overhead.": ("Inhale, rise all the way up. Urdhva Hastasana.", "Nefes al, tamamen yüksel. Urdhva Hastasana."),
 "Exhale, tadasana. Arms by your sides.": ("Exhale, Tadasana. Arms by your sides.", "Nefes ver, Tadasana. Kollar yanlarda."),
 # cardio / arms / core / cool-down
 "Round one. Chair pose pulses. Sit low, and pulse up and down. Weight in your heels.": ("Round one. Chair pose pulses, Utkatasana. Sit low, and pulse up and down. Weight in your heels.", "Birinci tur. Sandalye itişleri, Utkatasana. Alçağa otur, yukarı aşağı it. Ağırlık topuklarda."),
 "Tuck the toes, and lower to a hover. Hold.": ("Tuck the toes, and lower to a hover. Chaturanga Dandasana. Hold.", "Parmakları kıvır, alçakta bekle. Chaturanga Dandasana. Bekle."),
 "Release into upward dog.": ("Release into upward dog, Urdhva Mukha Svanasana.", "Yukarı bakan köpeğe bırak, Urdhva Mukha Svanasana."),
 "Sit back into child's pose.": ("Sit back into child's pose, Balasana.", "Çocuk pozuna otur, Balasana."),
 "Lift the hips high and let your head drop back. Breathe.": ("Ardha Purvottanasana. Lift the hips high and let your head drop back. Breathe.", "Ardha Purvottanasana. Kalçayı yukarı kaldır, başını geriye bırak. Nefes al."),
 "Round one. Sit down, lean back, and lift your legs into boat pose. Long spine, arms reach forward.": ("Round one. Sit down, lean back, and lift your legs into boat pose, Navasana. Long spine, arms forward.", "Birinci tur. Otur, geriye yaslan, bacaklarını kaldır, tekne pozu, Navasana. Omurga uzun, kollar öne."),
 "Round two. Sit down, lean back, and lift your legs into boat pose. Long spine, arms reach forward.": ("Round two. Sit down, lean back, and lift your legs into boat pose, Navasana. Long spine, arms forward.", "İkinci tur. Otur, geriye yaslan, bacaklarını kaldır, tekne pozu, Navasana. Omurga uzun, kollar öne."),
 "Roll onto one hand for side plank. Stack your feet and lift the top arm.": ("Roll onto one hand for side plank, Vasisthasana. Stack your feet and lift the top arm.", "Yan plank için bir elinin üstüne dön, Vasisthasana. Ayakları üst üste koy, üstteki kolu kaldır."),
 "Forearm plank. Lift your hips up into dolphin, then lower back to plank.": ("Forearm plank. Lift your hips up into dolphin, Ardha Pincha Mayurasana, then lower back to plank.", "Ön kol plank. Kalçanı kaldırıp yunusa geç, Ardha Pincha Mayurasana, sonra plank'a dön."),
 "Rest in child's pose. One more round.": ("Rest in child's pose, Balasana. One more round.", "Çocuk pozunda dinlen, Balasana. Bir tur daha."),
 "Come up to standing, and slow everything down.": ("Come up to standing in Tadasana, and slow everything down.", "Tadasana'da ayağa kalk ve her şeyi yavaşlat."),
 "Fold forward. Bend the knees as much as you like, and let your head hang heavy.": ("Fold forward into Uttanasana. Bend the knees as much as you like, and let your head hang heavy.", "Uttanasana'ya eğil. Dizleri istediğin kadar bük, başını ağırca sarkıt."),
 "Bring one knee forward behind your wrist, and lay the back leg long. Keep the front foot flexed.": ("Pigeon, Eka Pada Rajakapotasana. Bring one knee forward behind your wrist, and lay the back leg long. Front foot flexed.", "Güvercin, Eka Pada Rajakapotasana. Bir dizi bileğinin arkasına getir, arka bacağı uzat. Ön ayak flex."),
 "Other side. Bring the other knee forward.": ("Other side. Bring the other knee forward. Eka Pada Rajakapotasana.", "Diğer taraf. Öbür dizi öne getir. Eka Pada Rajakapotasana."),
 "Come to sit with your legs long. Inhale, lengthen your spine. Exhale, fold forward over your legs.": ("Come to sit with your legs long, Paschimottanasana. Inhale, lengthen your spine. Exhale, fold forward.", "Bacaklar uzun otur, Paschimottanasana. Nefes alırken omurganı uzat. Verirken öne eğil."),
 "Lie on your back. Hug your knees in, then let them fall to one side. Arms open wide.": ("Supta Matsyendrasana. Lie on your back. Hug your knees in, then let them fall to one side. Arms open wide.", "Supta Matsyendrasana. Sırtüstü uzan. Dizlerini kendine çek, sonra bir yana bırak. Kollar iki yana açık."),
 "Hug both knees into your chest. Rock gently side to side.": ("Hug both knees into your chest, Apanasana. Rock gently side to side.", "İki dizini göğsüne sarıl, Apanasana. Hafifçe sağa sola sallan."),
 "Release your legs long, and let your arms rest by your sides. Close your eyes. Let your whole body be heavy.": ("Savasana. Release your legs long, and let your arms rest by your sides. Close your eyes. Let your whole body be heavy.", "Savasana. Bacaklarını uzat, kolların yanında dinlensin. Gözlerini kapat. Bütün vücudun ağırlaşsın."),
}
# fast flows: Sanskrit names on rounds 1, 3 and 5
SUN_A_FAST_SK = [('arms_up', 'Inhale, Urdhva Hastasana.', 'Inhale, arms up.'), ('fold', 'Exhale, Uttanasana.'), ('halflift', 'Inhale, Ardha Uttanasana.'),
                 ('plank', 'Exhale, step back. Phalakasana.'), ('plank', 'Inhale, Phalakasana.'), ('chaturanga', 'Exhale, Chaturanga.'),
                 ('updog', 'Inhale, Urdhva Mukha Svanasana.'), ('downdog', 'Exhale, Adho Mukha Svanasana.'),
                 ('downdog', 'Inhale, Adho Mukha Svanasana.'), ('fold', 'Exhale, step forward. Uttanasana.'),
                 ('halflift', 'Inhale, Ardha Uttanasana.'), ('fold', 'Exhale, Uttanasana.'),
                 ('arms_up', 'Inhale, Urdhva Hastasana.'), ('mountain', 'Exhale, Tadasana.')]
VIN_SK = [('plank', 'Exhale, step back. Phalakasana.'), ('plank', 'Inhale, Phalakasana.'), ('chaturanga', 'Exhale, Chaturanga.'),
          ('updog', 'Inhale, Urdhva Mukha Svanasana.'), ('downdog', 'Exhale, Adho Mukha Svanasana.')]
SUN_B_FAST_SK = ([('chair', 'Inhale, Utkatasana. Arms up.', 'Inhale, Utkatasana.'), ('fold', 'Exhale, Uttanasana.'), ('halflift', 'Inhale, Ardha Uttanasana.')] + VIN_SK +
                 [('lunge_hands', 'Inhale, right foot forward.'), ('w1_prep', 'Exhale, ground the back heel.'),
                  ('warrior1', 'Inhale, Virabhadrasana One.'), ('warrior1', 'Exhale, stay.'), ('warrior1', 'Inhale, reach up.')] + VIN_SK +
                 [('lunge_hands_l', 'Inhale, left foot forward.'), ('w1_prep_l', 'Exhale, ground the back heel.'),
                  ('warrior1_l', 'Inhale, Virabhadrasana One.'), ('warrior1_l', 'Exhale, stay.'), ('warrior1_l', 'Inhale, reach up.')] + VIN_SK +
                 [('downdog', 'Inhale, Adho Mukha Svanasana.'), ('fold', 'Exhale, step forward. Uttanasana.'),
                  ('halflift', 'Inhale, Ardha Uttanasana.'), ('fold', 'Exhale, Uttanasana.'), ('chair', 'Inhale, Utkatasana.'),
                  ('mountain', 'Exhale, Tadasana.')])
FAST_TR = {
 'Inhale, Urdhva Hastasana.': 'Nefes al, Urdhva Hastasana.', 'Exhale, Uttanasana.': 'Nefes ver, Uttanasana.',
 'Inhale, Ardha Uttanasana.': 'Nefes al, Ardha Uttanasana.', 'Exhale, step back. Phalakasana.': 'Nefes ver, geri adım. Phalakasana.',
 'Inhale, Phalakasana.': 'Nefes al, Phalakasana.', 'Inhale, right foot forward.': 'Nefes al, sağ ayak öne.', 'Inhale, left foot forward.': 'Nefes al, sol ayak öne.', 'Exhale, ground the back heel.': 'Nefes ver, arka topuğu yere bas.', 'Exhale, stay.': 'Nefes ver, kal.', 'Inhale, reach up.': 'Nefes al, yukarı uzan.', 'Inhale, Adho Mukha Svanasana.': 'Nefes al, Adho Mukha Svanasana.', 'Exhale, step forward. Uttanasana.': 'Nefes ver, öne adım. Uttanasana.', 'Exhale, Chaturanga.': 'Nefes ver, Chaturanga.',
 'Inhale, Urdhva Mukha Svanasana.': 'Nefes al, Urdhva Mukha Svanasana.', 'Exhale, Adho Mukha Svanasana.': 'Nefes ver, Adho Mukha Svanasana.',
 'Inhale, step forward. Ardha Uttanasana.': 'Nefes al, öne adım. Ardha Uttanasana.', 'Exhale, Tadasana.': 'Nefes ver, Tadasana.',
 'Inhale, Utkatasana. Arms up.': 'Nefes al, Utkatasana. Kollar yukarı.', 'Inhale, Utkatasana.': 'Nefes al, Utkatasana.',
 'Inhale, right foot up. Virabhadrasana One.': 'Nefes al, sağ ayak öne. Virabhadrasana Bir.',
 'Inhale, left foot up. Virabhadrasana One.': 'Nefes al, sol ayak öne. Virabhadrasana Bir.',
 'Round three. Inhale, Urdhva Hastasana.': 'Üçüncü tur. Nefes al, Urdhva Hastasana.', 'Last round. Inhale, Urdhva Hastasana.': 'Son tur. Nefes al, Urdhva Hastasana.',
 'Inhale, Virabhadrasana One.': 'Nefes al, Virabhadrasana Bir.',
 'Round three. Inhale, Utkatasana.': 'Üçüncü tur. Nefes al, Utkatasana.', 'Last round. Inhale, Utkatasana.': 'Son tur. Nefes al, Utkatasana.',
}

# King Pigeon series
_SK2 = {'bharadvaja': 'Bharadvajasana', 'bigtoe': 'Utthita Hasta Padangusthasana', 'butterfly': 'Baddha Konasana',
        'camel': 'Ustrasana', 'crescent': 'Ashta Chandrasana', 'goddess': 'Utkata Konasana', 'halfmoon': 'Ardha Chandrasana',
        'happybaby': 'Ananda Balasana', 'kingpigeon': 'Eka Pada Raja Kapotasana', 'kingpigeon_full': 'Eka Pada Raja Kapotasana',
        'kneeltall': 'Vajrasana', 'lunge_hands': 'Virabhadrasana I', 'matsyendra': 'Ardha Matsyendrasana',
        'prasarita': 'Prasarita Padottanasana', 'revhalfmoon': 'Parivrtta Ardha Chandrasana', 'revwarrior': 'Viparita Parsvakonasana',
        'seat_heart': 'Sukhasana', 'sideangle': 'Utthita Parsvakonasana', 'stand_wide': 'Tadasana', 'standpigeon': 'Eka Pada Utkatasana',
        'supta_butterfly': 'Supta Baddha Konasana', 'tree': 'Vrksasana', 'triangle': 'Utthita Trikonasana', 'vajrasana': 'Vajrasana',
        'warrior2': 'Virabhadrasana II', 'warrior3': 'Virabhadrasana III'}
for _k, _v in _SK2.items():
    POSE_SK.setdefault(_k, _v)
    for _s in ('_l', '_m'):
        POSE_SK.setdefault(_k + _s, _v)

# qi gong warm-up after the teacher's video: Paida (pāi dǎ) is named; the loosening moves are not
for _k in list(__import__('poses').POSES):
    if _k.startswith('pd_'):
        POSE_SK.setdefault(_k, 'Pāi dǎ')
POSE_SK.setdefault('malasana_floor', 'Malasana')
