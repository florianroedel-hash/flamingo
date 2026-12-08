# flamingo portal

Unabhängige studentische Initiative — Studierende in Architektur & Raumplanung an der TU Wien.

## Architektur
- **Frontend (`index.html`):** Statische, schnelle Website für GitHub Pages (inkl. Instagram iOS In-App-Browser Support).
- **Daten-Snapshot (`data.json`):** Sofortiges Laden (< 0,2 s) beim Erstbesuch; wird alle 4 Stunden automatisch über GitHub Actions (`.github/workflows/sync-data.yml`) aus dem Google Apps Script JSON-Endpunkt aktualisiert.
- **Live-Abgleich:** Beim Öffnen holt die Seite zusätzlich im Hintergrund die aktuellen Live-Daten (Thema, Farbe, Themenbeschreibung, Links, Jobs, Veranstaltungen) direkt vom Google Apps Script Endpunkt (`?format=json`) und speichert sie im Browser-Cache.
- **Backend (`apps-script/`, lokal in `.gitignore`):** Das zugehörige Google Apps Script Projekt liegt lokal im Unterordner `apps-script/` und wird aus Datenschutzgründen (Drive-/Sheet-IDs) nicht ins öffentliche Repository gepusht.
