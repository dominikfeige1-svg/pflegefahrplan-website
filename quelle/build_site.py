# -*- coding: utf-8 -*-
"""Baut die Werkzeugseiten der Website aus einer einzigen Quelle.

Hintergrund: Die urspruengliche Buildkette (website/src/app.html + build_site.py)
ging am 12.11.2026 mit dem Arbeitsbereich verloren (D357). Beim Nacharbeiten der
Bandliste am 28.11.2026 stellte sich heraus: Alle 21 ausgelieferten Werkzeugseiten
waren byte-identisch; die Seite erkennt am Pfad, welches Werkzeug sie zeigt.

Seit D388 ist die Seite aufgeteilt:

    app.css    das Stylesheet
    app.js     die ganze Anwendung
    seite.html die 1 KB grosse Huelle, die beides laedt

Dieses Skript schreibt die Huelle an die 21 Adressen und legt `app.css` und
`app.js` einmal unter `werkzeuge/` ab. Der Gewinn: Eine Aenderung an Text oder
Logik beruehrt nur noch `app.js` (oder `app.css`) – also eine Datei statt 21.

Aufruf:   python3 build_site.py [ZIELORDNER]
Standard-Zielordner ist ../website (ein Klon von pflegefahrplan-website).
"""
import hashlib
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
HUELLE = os.path.join(HIER, 'seite.html')
MITDATEIEN = [('app.css', os.path.join(HIER, 'app.css')),
              ('app.js', os.path.join(HIER, 'app.js'))]

# Die 21 Adressen: die Werkzeug-Startseite und 20 Werkzeuge.
WERKZEUGE = [
    'antrag', 'antragsdatum', 'aufgabenplan', 'beobachtung', 'ein-seiten-plan',
    'formulierungen', 'fristen', 'gesamtuebersicht', 'ichzeit', 'ideenbox',
    'kontaktliste', 'lebensbereiche', 'leistungen', 'notizkarte', 'ordner',
    'pflegetagebuch', 'teilschritte', 'unterlagen', 'widerspruch', 'wochenplan',
]


def seiten():
    yield os.path.join('werkzeuge', 'index.html')
    for w in WERKZEUGE:
        yield os.path.join('werkzeuge', w, 'index.html')


def _schreiben(pfad, inhalt):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'wb') as f:
        f.write(inhalt)


def bauen(zielordner):
    with open(HUELLE, 'rb') as f:
        huelle = f.read()
    for rel in seiten():
        _schreiben(os.path.join(zielordner, rel), huelle)
    for name, quelle in MITDATEIEN:
        with open(quelle, 'rb') as f:
            _schreiben(os.path.join(zielordner, 'werkzeuge', name), f.read())
    return hashlib.sha256(huelle).hexdigest()


def pruefen(zielordner, huellensumme):
    fehler = []
    for rel in seiten():
        pfad = os.path.join(zielordner, rel)
        if not os.path.exists(pfad):
            fehler.append('fehlt: ' + rel)
            continue
        with open(pfad, 'rb') as f:
            if hashlib.sha256(f.read()).hexdigest() != huellensumme:
                fehler.append('weicht ab: ' + rel)
    for name, quelle in MITDATEIEN:
        ziel = os.path.join(zielordner, 'werkzeuge', name)
        if not os.path.exists(ziel):
            fehler.append('fehlt: werkzeuge/' + name)
            continue
        if open(ziel, 'rb').read() != open(quelle, 'rb').read():
            fehler.append('weicht ab: werkzeuge/' + name)
    return fehler


def main():
    ziel = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, '..', 'website')
    ziel = os.path.abspath(ziel)
    if not os.path.isdir(ziel):
        sys.exit('Zielordner gibt es nicht: ' + ziel)
    summe = bauen(ziel)
    fehler = pruefen(ziel, summe)
    print('21 Seiten + app.css + app.js geschrieben nach %s' % ziel)
    print('SHA-256 der Huelle: %s' % summe)
    if fehler:
        print('PROBLEME:')
        for f in fehler:
            print(' -', f)
        sys.exit(1)
    print('Alles geschrieben und gegengeprueft.')


if __name__ == '__main__':
    main()
