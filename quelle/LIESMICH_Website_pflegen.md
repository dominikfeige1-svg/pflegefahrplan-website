# Website mein-pflegefahrplan.de ändern – der ganze Ablauf

Stand 28.11.2026 (D388). Dieser Ordner **ist** die Quelle der Werkzeugseiten.

---

## Was hier liegt

| Datei | Bedeutung |
|---|---|
| `app.js` | Die ganze Anwendung: Werkzeuge, Texte, Bandlisten, Logik. **Hier wird fast immer geändert.** |
| `app.css` | Das Stylesheet. |
| `seite.html` | Die 1 KB große Hülle, die `app.css` und `app.js` lädt. Ändert sich so gut wie nie. |
| `build_site.py` | Schreibt die Hülle an die 21 Adressen und legt `app.css`/`app.js` unter `werkzeuge/` ab. |
| `app.html` | Die alte Fassung mit allem in einer Datei, Stand vor der Aufteilung. Nur als Rückfallebene. |

**Warum so?** Bis zum 28.11.2026 lagen CSS und JavaScript in jeder der 21 Werkzeugseiten
eingebettet – alle 21 Dateien waren byte-identisch und mussten bei jeder Änderung einzeln
hochgeladen werden. Seit der Aufteilung berührt eine inhaltliche Änderung nur noch `app.js`:
**eine Datei statt 21.** Die ursprüngliche, größere Buildkette ging am 12.11.2026 mit dem
Arbeitsbereich verloren (D357); diese Fassung ersetzt sie vollständig.

---

## Ablauf einer Änderung

1. **`app.js` bearbeiten** (oder `app.css` fürs Aussehen). Die 21 Seiten im Website-Ordner
   nie einzeln anfassen.
2. **Örtlich prüfen:** im Website-Klon `python3 -m http.server 8731` starten und
   `http://localhost:8731/werkzeuge/ideenbox/?band=5&kapitel=1` aufrufen.
   Wichtig: über den Server testen, nicht die Datei direkt öffnen – sonst greift die
   Pfad-Erkennung nicht.
3. **Bauen:** `python3 build_site.py /pfad/zum/klon` – meldet „Alles geschrieben und
   gegengeprüft."
4. **Veröffentlichen:** im Normalfall genügt jetzt `werkzeuge/app.js` (siehe unten).
5. **Gegenprüfen:** Klon frisch ziehen, mit dem lokalen Stand vergleichen, eine Live-Adresse
   aufrufen.

---

## Veröffentlichen: drei Wege

Repo `dominikfeige1-svg/pflegefahrplan-website`, Branch `main`.
GitHub Pages baut nach jedem Commit automatisch, Dauer etwa eine Minute.

**A – Git mit Zugangsschlüssel (schnellster Weg, einmal einrichten).**
Fine-grained Personal Access Token mit Schreibrecht nur für dieses Repo anlegen
(GitHub → Settings → Developer settings → Tokens), klonen, `git add -A && git commit && git push`.
Der Token gehört in den Passwort-Manager; Claude tippt ihn nicht ein.

**B – GitHub Desktop.** Klonen, Dateien ersetzen, committen, pushen.

**C – Hochladen über die GitHub-Weboberfläche.** Seit der Aufteilung meist nur noch
**eine** Datei: `https://github.com/dominikfeige1-svg/pflegefahrplan-website/upload/main/werkzeuge`
aufrufen, `app.js` hineinziehen, Commit.
**Stolperstein:** Ist die Commit-Nachricht länger als 50 Zeichen, blendet GitHub einen
ProTip-Hinweis ein, der den grünen Knopf nach unten schiebt – ein Klick auf die alte Stelle
geht ins Leere und der Commit passiert still nicht. Kurze Nachricht verwenden und hinterher
prüfen, ob die Datei wirklich neu ist.

---

## Was wo steht (in `app.js`)

| Suchbegriff | Was dort geregelt ist |
|---|---|
| `var BANDNAME` | Bandnummer → Titel. Für einen neuen Band hier ergänzen. |
| `function shape(` | Form neben der Kopfzeile je Band (1 Kreis, 2 Dreieck, 3 Viereck, sonst allgemein). |
| `var TOOLS` | Alle Werkzeuge: Titel, Band, Kapitel, Felder, Knöpfe. |
| `var ORDER` | Welche Werkzeuge zu welchem Band gehören und in welcher Reihenfolge. |
| `ohneEigene` | Hinweis für Bände ohne eigenen Werkzeugsatz. |
| `herkunft` | Kopfzeile, wenn jemand aus einem anderen Band auf ein Werkzeug kommt. |
| `renderStart(` / `renderTool(` | Werkzeug-Startseite / einzelne Werkzeugseite. |

### Einen neuen Band aufnehmen (Beispiel Band 6)

1. In `BANDNAME` ergänzen: `6:'Band 6 · Gesundheit erhalten und fördern'`.
2. Ohne eigene Werkzeuge ist nichts weiter zu tun: Die Ideenbox zeigt die richtige Kopfzeile,
   die Startseite den Hinweis „Für Band 6 gibt es keine eigenen Werkzeuge …".
3. Mit eigenen Werkzeugen: Werkzeuge in `TOOLS` anlegen, in `ORDER` unter `6:[…]` auflisten,
   und jeden neuen Ordnernamen in `build_site.py` in die Liste `WERKZEUGE` aufnehmen.
4. Eigene Form gewünscht: in `shape()` ergänzen.
5. Für die Hörtexte eines neuen Bandes: MP3s nach `hoertexte/` im Repo, benannt
   `studio_B6_K1.mp3` bis `…K9.mp3`.

---

## Andere Teile der Website

Außerhalb von `werkzeuge/` liegen eigenständige Seiten, die **nicht** aus dieser Quelle
gebaut werden und einzeln bearbeitet werden:
`index.html` (Startseite), `buecher/`, `aktuell/`, `impressum/`, `datenschutz/`,
`hoertexte/` (MP3s), `vorlagen/` (Druckvorlagen als PDF), `CNAME`, `.nojekyll`, `.htaccess`.
