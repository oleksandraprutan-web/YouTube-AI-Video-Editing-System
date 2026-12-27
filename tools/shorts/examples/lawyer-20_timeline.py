# Lawyer short 20 — "stwierdzenie nabycia spadku ≠ dział spadku" (51.0 s). Modern style, orange + navy.
# 18.60–28.93 blue placeholder → asset division scene; 28.93–36.37 orange placeholder → sibling conflict → court.
SRC = 'src/video.mp4'
SUB_SIZE = 62
STEMS = 'sep/htdemucs/audio'
MUSIC_GAIN_DB = -80
SFX_GAIN_DB = -4

ZOOMS = [(0, 1.0)]
CUTS = [8.40, 12.40, 18.60, 28.93, 36.37, 44.43]
COURTS = [(0.30, 7.10, 'POSTANOWIENIE SĄDU', [(1.66, 'STWIERDZENIE NABYCIA'), (2.64, 'SPADKU PO RODZICU')], 'WSZYSTKO ZAŁATWIONE?', 4.62, 290)]
BEHIND = [(7.40, 8.38, ['NIEKONIECZNIE'], 380, (244, 122, 58), 100)]
FOURS = [(9.40, 12.38, [11.56, 11.72], 'DWA ETAPY', 11.80, 290)]
STEPS = [(12.50, 18.55, 1, 'POTWIERDZENIE\nDZIEDZICZENIA', [(16.56, 'KTO?'), (17.62, 'W JAKIEJ CZĘŚCI?')], 300)]
SCENES = [(18.60, 28.93, {'fn': 'scene_division_v2', 'style': 'pie', 'title': 'DZIAŁ SPADKU', 't_q': 20.76, 'q': 'KTO CO DOSTANIE?',
           't_heirs': 21.34, 'heirs': ['BRAT', 'TY', 'SIOSTRA'],
           'assets': [(23.32, 'home', 'MIESZKANIE', 1), (24.52, 'car', 'SAMOCHÓD', 0), (25.76, 'cash', 'PIENIĄDZE', 2)]}),
          (28.93, 36.37, {'fn': 'scene_conflict_modern', 'title': 'MIĘDZY RODZEŃSTWEM', 't_conflict': 31.28, 'l_conflict': 'KONFLIKT',
           't_break': 32.54, 'l_break': 'BRAK POROZUMIENIA', 't_court': 35.08, 'l_court': 'WNIOSEK DO SĄDU'})]
VS = []
ICHOICES = [(37.10, 44.30, 'SĄD', 'NOTARIUSZ', 38.80, 43.56, 'GDY WSZYSCY ZGODNI', 420)]
NEQS = [(45.40, 50.95, 'POTWIERDZENIE\nDZIEDZICZENIA', 45.86, 'PODZIAŁ\nMAJĄTKU', 48.70, 47.28, 400)]

SFX = [('pop1.wav', 0.32, -21, 'start'), ('click1.wav', 1.66, -22, 'start'), ('click1.wav', 2.64, -22, 'start'), ('pop2.wav', 4.62, -21, 'start'),
       ('pop_low.wav', 7.48, -19, 'start'),
       ('click1.wav', 11.56, -21, 'start'), ('click1.wav', 11.72, -21, 'start'), ('pop_low.wav', 11.80, -20, 'start'),
       ('pop1.wav', 12.52, -21, 'start'), ('pop2.wav', 16.56, -22, 'start'), ('pop2.wav', 17.62, -22, 'start'),
       ('whoosh_el.wav', 18.60, -21, 'peak'), ('pop1.wav', 21.34, -22, 'start'), ('pop2.wav', 23.32, -22, 'start'), ('pop2.wav', 24.52, -22, 'start'), ('pop2.wav', 25.76, -22, 'start'),
       ('whoosh_el.wav', 28.93, -22, 'peak'), ('pop_low.wav', 31.28, -19, 'start'), ('pop1.wav', 32.54, -22, 'start'), ('pop2.wav', 35.08, -21, 'start'),
       ('whoosh_el.wav', 36.37, -22, 'peak'), ('pop1.wav', 37.20, -21, 'start'), ('click1.wav', 38.80, -22, 'start'), ('pop2.wav', 40.80, -22, 'start'), ('pop2.wav', 43.56, -21, 'start'),
       ('pop1.wav', 45.86, -21, 'start'), ('pop_low.wav', 47.28, -19, 'start'), ('pop2.wav', 48.70, -21, 'start')]
