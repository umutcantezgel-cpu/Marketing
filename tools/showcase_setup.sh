#!/usr/bin/env bash
# Richtet den Cloud-Container für die Showcase-Videos ein. Mehrfach aufrufbar: Vorhandenes bleibt unverändert.
# Prüft Node mit Playwright und Chromium, ffmpeg (sonst pip imageio-ffmpeg), Pillow und die Schriften im Repo,
# legt ~/Marketing an und klont ~/Marketing-Bilder, falls der Zugriff da ist.
set -u
ok=1
say() { printf '%s\n' "$*"; }

[ -e "$HOME/Marketing" ] || ln -s /home/user/Marketing "$HOME/Marketing"
REPO="$HOME/Marketing"

if command -v node >/dev/null 2>&1 && node -e "require('playwright')" >/dev/null 2>&1; then
  if node -e "const {chromium}=require('playwright');chromium.launch().then(b=>b.close()).catch(()=>process.exit(1))" >/dev/null 2>&1; then
    say "Playwright mit Chromium: ok"
  else
    say "FEHLT: Chromium startet nicht (Playwright ist da, Browser nicht). Nicht 'playwright install' ausführen; vorinstallierten Browser prüfen."
    ok=0
  fi
else
  say "FEHLT: Node mit Playwright (require('playwright'))"
  ok=0
fi

if command -v ffmpeg >/dev/null 2>&1; then
  say "ffmpeg: ok ($(ffmpeg -version | head -1 | cut -d' ' -f3))"
elif python3 -c "import imageio_ffmpeg" >/dev/null 2>&1; then
  say "ffmpeg: über imageio-ffmpeg"
else
  python3 -m pip install -q --disable-pip-version-check "imageio-ffmpeg==0.6.0" >/dev/null 2>&1 \
    && say "ffmpeg: imageio-ffmpeg installiert" || { say "FEHLT: ffmpeg (pip imageio-ffmpeg gescheitert)"; ok=0; }
fi

if python3 -c "import PIL" >/dev/null 2>&1; then
  say "Pillow: ok"
else
  python3 -m pip install -q --disable-pip-version-check "pillow==11.3.0" >/dev/null 2>&1 \
    && say "Pillow: installiert" || { say "FEHLT: Pillow"; ok=0; }
fi

for f in Inter-Medium.otf Inter-Bold.otf Inter-ExtraBold.otf; do
  [ -f "$REPO/tools/fonts/$f" ] || { say "FEHLT: tools/fonts/$f"; ok=0; }
done
[ -f "$REPO/tools/showcase_assets/coday-icon.png" ] || { say "FEHLT: tools/showcase_assets/coday-icon.png"; ok=0; }

if [ -d "$HOME/Marketing-Bilder/.git" ]; then
  say "Marketing-Bilder: vorhanden"
elif GIT_TERMINAL_PROMPT=0 git clone -q https://github.com/umutcantezgel-cpu/Marketing-Bilder "$HOME/Marketing-Bilder" 2>/dev/null; then
  say "Marketing-Bilder: geklont"
else
  say "HINWEIS: Marketing-Bilder nicht erreichbar (Repo fehlt oder kein Zugriff); Medien bleiben lokal."
fi

[ "$ok" = 1 ] && say "Showcase-Einrichtung: bereit" || { say "Showcase-Einrichtung: unvollständig"; exit 1; }
