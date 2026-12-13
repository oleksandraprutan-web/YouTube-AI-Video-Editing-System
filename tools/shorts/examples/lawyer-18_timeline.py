# Lawyer short 18 — "narcyz a władza rodzicielska" (53.7 s), new speaker; modern style, orange + navy.
# 40.97–45.47 orange placeholder → label scene.
SRC = 'src/video.mp4'
SUB_SIZE = 62
STEMS = 'sep/htdemucs/audio'
MUSIC_GAIN_DB = -80
SFX_GAIN_DB = -4

ZOOMS = [(0, 1.0)]
CUTS = [6.63, 11.60, 19.43, 21.50, 33.53, 40.97, 45.47]
COURTS = [(0.30, 3.75, 'WNIOSEK DO SĄDU', [(0.68, 'ROZWÓD Z NARCYZEM'), (1.92, 'OGRANICZENIE WŁADZY')], 'RODZICIELSKIEJ', 2.96, 290)]
BEHIND = [(4.86, 6.60, ['JEDNA', 'WAŻNA RZECZ'], 470, (244, 122, 58), 118),
          (10.74, 11.58, ['NIE', 'WYSTARCZY'], 470, (244, 122, 58), 140),
          (19.60, 21.45, ['CO MA', 'ZNACZENIE?'], 470, (244, 122, 58), 128),
          (51.18, 53.65, ['DECYZJA', 'SĄDU'], 470, (244, 122, 58), 160)]
BUBBLES = [(7.40, 10.70, [(7.62, 'WYSOKI SĄDZIE…', (330, 380), 'L'), (9.76, 'ON JEST NARCYZEM!', (690, 500), 'R')])]
VS = [(12.30, 19.40, 'JAK GO\nNAZYWASZ', 13.60, 14.70, 'BEZ ZNACZENIA', 'WPŁYW NA\nDZIECKO', 17.82, 'MA ZNACZENIE', 300)]
NUMLIST = [(23.84, 33.45, [(23.84, 'UTRUDNIA KONTAKT'), (25.60, 'STAWIA WARUNKI'), (29.72, 'SAM DECYDUJE O ZDROWIU')], 70)]
TUGS = [(34.70, 40.90, 38.78, 'DZIECKO W KONFLIKCIE', 290)]
SCENES = [(40.97, 45.47, {'fn': 'scene_label_modern', 'tag': 'NARCYZ', 't_lens': 42.76, 't_x': 44.80,
           'msg': [(41.86, 'NIE UDOWADNIAJ'), (42.40, 'ETYKIETY')]})]
VS += [(45.60, 51.00, 'KONKRETNE\nZACHOWANIA', 45.90, 99, '', 'DOBRO\nDZIECKA', 48.68, 'WPŁYW', 300)]

SFX = [('pop1.wav', 0.32, -21, 'start'), ('click1.wav', 1.92, -22, 'start'), ('pop2.wav', 2.96, -22, 'start'),
       ('pop_low.wav', 4.86, -19, 'start'),
       ('msg_sent.wav', 7.62, -23, 'start'), ('msg_in.wav', 9.76, -23, 'start'), ('pop_low.wav', 10.74, -19, 'start'),
       ('pop1.wav', 13.60, -21, 'start'), ('marker_s.wav', 14.70, -26, 'start'), ('pop2.wav', 17.82, -21, 'start'),
       ('pop_low.wav', 19.60, -20, 'start'),
       ('click1.wav', 23.84, -21, 'start'), ('click1.wav', 25.60, -21, 'start'), ('click1.wav', 29.72, -21, 'start'),
       ('pop1.wav', 34.72, -21, 'start'), ('swipe.wav', 38.78, -24, 'start'),
       ('whoosh_el.wav', 40.97, -21, 'peak'), ('whoosh1.wav', 42.76, -24, 'peak'), ('click2.wav', 44.80, -21, 'start'),
       ('whoosh_el.wav', 45.47, -22, 'peak'), ('pop1.wav', 45.90, -21, 'start'), ('pop2.wav', 48.68, -21, 'start'),
       ('star_s.wav', 51.20, -26, 'start')]
