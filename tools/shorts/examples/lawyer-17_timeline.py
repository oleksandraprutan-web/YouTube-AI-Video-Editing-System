# Lawyer short 17 — "opieka naprzemienna oczami dziecka" (36.1 s). Modern style, orange + navy.
# 6.30–14.67 blue placeholder → suitcase scene.
SRC = 'src/video.mp4'
SUB_SIZE = 62
STEMS = 'sep/htdemucs/audio'
MUSIC_GAIN_DB = -80
SFX_GAIN_DB = -4

ZOOMS = [(0, 1.0)]
CUTS = [6.30, 14.67, 24.87]
TOGGLES2 = [(0.05, 3.60, 'TYDZIEŃ U MAMY', 'TYDZIEŃ U TATY', 1.10, 2.44, 'SPRAWIEDLIWIE?', 170)]
BEHIND = [(5.36, 6.28, ['KOSZMAR'], 520, (244, 122, 58), 165)]
SCENES = [(6.30, 14.67, {'fn': 'scene_suitcase_modern', 'title': 'CO TYDZIEŃ\nPRZEPROWADZKA',
           't_week': 7.56, 't_homes': 8.0, 'home_a': 'DOM MAMY', 'home_b': 'DOM TATY', 't_suitcase': 8.18, 't_move': 9.12,
           'items': [(10.98, 'book', 'PODRĘCZNIK'), (12.82, 'toy', 'ZABAWKA'), (13.60, 'shirt', 'STRÓJ')],
           't_forgot': 10.30, 'forgot': 'ZAPOMNIANE W DRUGIM DOMU'})]
PALMS = [(16.22, 17.10, 'SUROWE ZASADY', [(16.22, 790, 1215), (17.10, 760, 1180)], 'navy'),
         (18.56, 19.90, 'WSZYSTKO WOLNO', [(18.56, 420, 1290), (19.90, 420, 1280)], 'orange')]
TUGS = [(20.42, 24.80, 23.06, 'MAMA CZY TATA?', 250)]
CHIPS = [(33.84, 36.08, [(34.24, 'STABILIZACJA'), (35.36, 'BEZPIECZEŃSTWO')], 330)]
STRIKES = []

SFX = [('click1.wav', 0.46, -22, 'start'), ('swipe.wav', 1.10, -26, 'start'), ('pop1.wav', 2.44, -21, 'start'),
       ('pop_low.wav', 5.80, -19, 'start'),
       ('whoosh_el.wav', 6.30, -21, 'peak'), ('click1.wav', 7.56, -23, 'start'), ('pop1.wav', 8.18, -22, 'start'), ('swipe.wav', 9.12, -25, 'start'),
       ('pop2.wav', 10.98, -22, 'start'), ('pop2.wav', 12.82, -22, 'start'), ('pop2.wav', 13.60, -22, 'start'),
       ('whoosh_el.wav', 14.67, -22, 'peak'), ('pop1.wav', 16.22, -21, 'start'), ('pop2.wav', 18.56, -21, 'start'),
       ('whoosh2.wav', 23.06, -23, 'peak'),
       ('pop1.wav', 34.24, -21, 'start'), ('pop2.wav', 35.36, -21, 'start')]
