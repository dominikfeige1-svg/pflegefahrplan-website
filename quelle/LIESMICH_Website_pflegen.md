# Website mein-pflegefahrplan.de ändern – der ganze Ablauf

Stand 28.11.2026 (D388). Dieser Ordner **ist** die Quelle der Werkzeugseiten.

---

## Was hier liegt

| Datei | Bedeutung |
|---|---|
| `app.html` | Die komplette Werkzeug-Anwendung. Eine einzige Datei: HTML, CSS, Schriften-Einbindung und das ganze JavaScript. |
| `build_site.py` | Kopiert `app.html` an die 21 Adressen im Website-Ordner und prüft danach, dass alle 21 identisch sind. |
| `LIESMICH_Website_pflegen.md` | Diese Anleitung. |

**Warum nur eine Datei?** Die ausgelieferten 21 Seiten (`werkzeuge/index.html` und
20 Werkzeugordner) sind byte-identisch. Die Seite erkennt am Pfad, welches Werkzeug
sie anzeigen soll. Die ursprüngliche, größere Buildkette ging am 12.11.2026 mit dem
Arbeitsbereich verloren (D357); diese Fassung ersetzt sie vollständig.

---

## Ablauf einer Änderung

1. **Nur `app.html` bearbeiten.** Niemals eine der 21 Kopien einzeln ändern, sonst
   laufen sie auseinander.
2. **Örtlich prüfen:** im Ordner des Website-Klons `python3 -m http.server 8731`
   starten und `http://localhost:8731/werkzeuge/ideenbox/?band=5&kapitel=1` aufrufen.
   Wichtig: über den Server testen, nicht die Datei direkt öffnen – sonst greift die
   Pfad-Erkennung nicht.
3. **Bauen:** `python3 build_site.py /pfad/zum/klon` – schreibt alle 21 Seiten und
   meldet „Alle 21 Seiten identisch mit der Quelle".
4. **Veröffentlichen** (siehe unten).
5. **Gegenprüfen:** Klon frisch ziehen und mit dem lokalen Stand vergleichen; danach
   mindestens eine Live-Adresse aufrufen.

---

## Veröffentlichen: drei Wege

Das Repo ist `dominikfeige1-svg/pflegefahrplan-website`, Branch `main`.
GitHub Pages baut nach jedem Commit automatisch, Dauer etwa eine Minute.

**A – Git mit Zugangsschlüssel (schnellster Weg, einmal einrichten).**
Einen Fine-grained Personal Access Token mit Schreibrecht nur für dieses eine Repo
anlegen (GitHub → Settings → Developer settings → Tokens), lokal klonen,
`git add -A && git commit && git push`. Ein Commit für alle 21 Dateien.
Der Token gehört in deinen Passwort-Manager; Claude tippt ihn nicht ein.

**B – GitHub Desktop.** Repo klonen, Dateien ersetzen, committen, pushen.
Gleicher Effekt wie A, ohne Token-Hantierung.

**C – Hochladen über die GitHub-Weboberfläche (ohne Einrichtung, aber mühsam).**
Für jeden der 21 Ordner `https://github.com/dominikfeige1-svg/pflegefahrplan-website/upload/main/werkzeuge/<ordner>`
aufrufen, die Datei hineinziehen, Commit. Ergibt 21 Commits.
**Stolperstein:** Ist die Commit-Nachricht länger als 50 Zeichen, blendet GitHub einen
ProTip-Hinweis ein, der den grünen Knopf nach unten schiebt – ein Klick auf die alte
Stelle geht dann ins Leere und der Commit passiert still nicht. Kurze Nachricht
verwenden und hinterher zählen, ob wirklich 21 Dateien neu sind.

---

## Was wo steht (in `app.html`)

| Suchbegriff | Was dort geregelt ist |
|---|---|
| `var BANDNAME` | Bandnummer → Titel. Für einen neuen Band hier ergänzen. |
| `function shape(` | Form neben der Kopfzeile je Band (Band 1 Kreis, 2 Dreieck, 3 Viereck, sonst allgemein). |
| `var TOOLS` | Alle Werkzeuge: Titel, Band, Kapitel, Felder, Knöpfe. |
| `var ORDER` | Welche Werkzeuge zu welchem Band gehören und in welcher Reihenfolge. |
| `ohneEigene` | Hinweis für Bände ohne eigenen Werkzeugsatz. |
| `renderStart(` | Die Werkzeug-Startseite. |
| `renderTool(` | Eine einzelne Werkzeugseite. |

### Einen neuen Band aufnehmen (Beispiel Band 6)

1. In `BANDNAME` ergänzen: `6:'Band 6 · Gesundheit erhalten und fördern'`.
2. Wenn Band 6 eigene Werkzeuge bekommt: die Werkzeuge in `TOOLS` anlegen und in
   `ORDER` unter `6:[…]` auflisten. Jedes neue Werkzeug braucht zusätzlich einen
   eigenen Ordner, den `build_site.py` in der Liste `WERKZEUGE` kennen muss.
3. Ohne eigene Werkzeuge ist nichts weiter zu tun – der Hinweis erscheint von selbst.
4. Wenn Band 6 eine eigene Form bekommen soll: in `shape()` ergänzen.

---

## Andere Teile der Website

Außerhalb von `werkzeuge/` liegen im Repo eigenständige Seiten, die **nicht** aus
dieser Quelle gebaut werden und einzeln bearbeitet werden:
`index.html` (Startseite), `buecher/`, `aktuell/`, `impressum/`, `datenschutz/`,
`hoertexte/` (die MP3-Dateien der Hörtexte), `vorlagen/` (Druckvorlagen als PDF),
`CNAME`, `.nojekyll`, `.htaccess`.
