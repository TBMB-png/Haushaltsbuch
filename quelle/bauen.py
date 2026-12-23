"""Baut index.html aus quelle/app.html und quelle/supabase.js.
Aufruf im Hauptordner: python3 quelle/bauen.py
Vorher in quelle/app.html die Zeile const BUILD='...' ändern, sonst bemerkt die App die neue Ausgabe nicht."""
from pathlib import Path

Q = Path(__file__).resolve().parent
app = (Q / 'app.html').read_text(encoding='utf-8')
lib = (Q / 'supabase.js').read_text(encoding='utf-8')
kopf = '''<!doctype html>
<html lang="de">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="manifest" href="manifest.json">
<link rel="icon" type="image/png" sizes="192x192" href="symbole/symbol-192.png">
<link rel="apple-touch-icon" href="symbole/symbol-apple-180.png">
<meta name="apple-mobile-web-app-title" content="Haushaltsbuch">
<meta name="theme-color" content="#f2f5f4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101715" media="(prefers-color-scheme: dark)">
<style>body{margin:0}[hidden]{display:none!important}</style>
'''
k = app.find('<script>')
bib = '<script>/* @supabase/supabase-js 2.119.2 (MIT-Lizenz), unverändert eingebettet */\n' + lib + '\n</script>\n'
(Q.parent / 'index.html').write_text(kopf + app[:k] + bib + app[k:], encoding='utf-8')
print('index.html gebaut')
