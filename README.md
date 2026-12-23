# Haushaltsbuch

Privates Haushaltsbuch als installierbare Web-App: https://tbmb-png.github.io/Haushaltsbuch/

- `index.html`: fertige App. Nicht von Hand ändern, sie wird gebaut.
- `quelle/app.html`: Quelltext der App. Änderungen kommen hier hinein.
- `quelle/bon-scan.txt`: Scan-Funktion für Supabase (Edge Function `bon-scan`). Wird dort von Hand eingefügt und bereitgestellt.
- `quelle/supabase.js`: Bibliothek @supabase/supabase-js 2.119.2 (MIT-Lizenz), unverändert.
- `quelle/bauen.py`: baut `index.html`. Vorher `BUILD` in `quelle/app.html` ändern.
- `manifest.json`, `symbole/`: Name und Symbole für die Installation auf dem Handy.

Dieses Repository ist öffentlich. Hier gehören keine geheimen Schlüssel, Passwörter, E-Mail-Adressen, Sicherungen, Exporte oder Bonfotos hinein.
