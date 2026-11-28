# -*- coding: utf-8 -*-
"""Erzeugt die Werkzeugseiten der Website aus einer einzigen Quelle.

Hintergrund: Die urspruengliche Buildkette (website/src/app.html + build_site.py)
ging am 12.11.2026 mit dem Arbeitsbereich verloren (D357). Beim Nacharbeiten der
Bandliste am 28.11.2026 (D387) stellte sich heraus: Alle 21 ausgelieferten
Werkzeugseiten sind **byte-identisch**. Die Seite erkennt am Pfad, welches
Werkzeug sie zeigen soll. Damit ist `app.html` die vollstaendige Quelle, und
dieses Skript ist der ganze Build.

Aufruf:   python3 build_site.py [ZIELORDNER]
Standard-Zielordner ist ../website (ein Klon von pflegefahrplan-website).
"""
import hashlib
import os
import shutil
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(HIER, 'app.html')

# Die 21 Adressen: die Werkzeug-Startseite und 20 Werkzeuge.
WERKZEUGE = [
    'antrag', 'antragsdatum', 'aufgabenplan', 'beobachtung', 'ein-seiten-plan',
    'formulierungen', 'fristen', 'gesamtuebersicht', 'ichzeit', 'ideenbox',
    'kontaktliste', 'lebensbereiche', 'leistungen', 'notizkarte', 'ordner',
    'pflegetagebuch', 'teilschritte', 'unterlagen', 'widerspruch', 'wochenplan',
]


def ziele():
    yield os.path.join('werkzeuge', 'index.html')
    for w in WERKZEUGE:
        yield os.path.join('werkzeuge', w, 'index.html')


def bauen(zielordner):
    with open(QUELLE, 'rb') as f:
        inhalt = f.read()
    pruefsumme = hashlib.sha256(inhalt).hexdigest()
    geschrieben = []
    for rel in ziele():
        pfad = os.path.join(zielordner, rel)
        os.makedirs(os.path.dirname(pfad), exist_ok=True)
        with open(pfad, 'wb') as f:
            f.write(inhalt)
        geschrieben.append(rel)
    return pruefsumme, geschrieben


def pruefen(zielordner, pruefsumme):
    fehler = []
    for rel in ziele():
        pfad = os.path.join(zielordner, rel)
        if not os.path.exists(pfad):
            fehler.append('fehlt: ' + rel)
            continue
        with open(pfad, 'rb') as f:
            if hashlib.sha256(f.read()).hexdigest() != pruefsumme:
                fehler.append('weicht ab: ' + rel)
    return fehler


def main():
    ziel = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, '..', 'website')
    ziel = os.path.abspath(ziel)
    if not os.path.isdir(ziel):
        sys.exit('Zielordner gibt es nicht: ' + ziel)
    summe, geschrieben = bauen(ziel)
    fehler = pruefen(ziel, summe)
    print('%d Seiten geschrieben nach %s' % (len(geschrieben), ziel))
    print('SHA-256 der Quelle: %s' % summe)
    if fehler:
        print('PROBLEME:')
        for f in fehler:
            print(' -', f)
        sys.exit(1)
    print('Alle 21 Seiten identisch mit der Quelle.')


if __name__ == '__main__':
    main()
