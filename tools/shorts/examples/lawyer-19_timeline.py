# Lawyer short 19 — "zgodny rozwód też wymaga przygotowania" (38.5 s). Modern style, orange + navy.
# 14.57–24.83 blue placeholder → court questions scene.
SRC = 'src/video.mp4'
SUB_SIZE = 62
STEMS = 'sep/htdemucs/audio'
MUSIC_GAIN_DB = -80
SFX_GAIN_DB = -4

ZOOMS = [(0, 1.0)]
CUTS = [6.70, 14.57, 24.83, 29.30]
CONSENTS = [(0.30, 5.35, [0.48, 1.00], 'ROZWÓD', 1.28, 'SĄD NIE ZAPYTA?', 3.44, 240)]
BEHIND = [(5.42, 6.68, ['NIC BARDZIEJ', 'MYLNEGO'], 470, (244, 122, 58), 118),
          (36.78, 38.50, ['PRZYGOTUJ', 'SIĘ'], 470, (244, 122, 58), 128)]
CHIPS = [(8.12, 9.90, [(8.36, 'BEZ ORZEKANIA O WINIE')], 300)]
COURTS = [(9.96, 14.50, 'SĄD MUSI USTALIĆ', [(11.12, 'TRWAŁY I ZUPEŁNY'), (12.98, 'ROZKŁAD POŻYCIA')], 'MAŁŻEŃSKIEGO', 13.84, 290)]
SCENES = [(14.57, 24.83, {'fn': 'scene_questions_modern', 'title': 'SĄD\nZAPYTA', 'items': [
           (16.66, 'heart', 'CZY NADAL\nKOCHASZ?'), (18.34, 'home', 'CZY MIESZKACIE\nRAZEM?'),
           (19.70, 'broken', 'CO DOPROWADZIŁO\nDO ROZPADU?'), (22.30, 'ring', 'CZY RATOWALIŚCIE\nMAŁŻEŃSTWO?')]})]
HILITES = [(25.60, 29.15, [(25.72, 'SĄD WERYFIKUJE', False), (27.34, 'SZANSĘ NA ODBUDOWĘ', True)], 300, 60)]
NEQS = [(30.40, 34.60, 'ZGODNA\nDECYZJA', 30.66, 'ROZWÓD', 32.18, 33.16, 300)]

SFX = [('pop1.wav', 0.32, -21, 'start'), ('click1.wav', 0.48, -22, 'start'), ('click1.wav', 1.00, -22, 'start'), ('pop2.wav', 1.28, -21, 'start'), ('pop_low.wav', 3.44, -20, 'start'),
       ('pop_low.wav', 5.42, -19, 'start'),
       ('pop1.wav', 8.36, -21, 'start'), ('pop1.wav', 9.96, -21, 'start'), ('click1.wav', 11.12, -22, 'start'), ('click1.wav', 12.98, -22, 'start'), ('pop2.wav', 13.84, -22, 'start'),
       ('whoosh_el.wav', 14.57, -21, 'peak'), ('pop1.wav', 16.66, -22, 'start'), ('pop1.wav', 18.34, -22, 'start'), ('pop1.wav', 19.70, -22, 'start'), ('pop1.wav', 22.30, -22, 'start'),
       ('whoosh_el.wav', 24.83, -22, 'peak'), ('marker_s.wav', 27.44, -27, 'start'),
       ('pop1.wav', 30.66, -21, 'start'), ('pop2.wav', 32.18, -21, 'start'), ('pop_low.wav', 33.16, -19, 'start'),
       ('star_s.wav', 36.80, -27, 'start')]
