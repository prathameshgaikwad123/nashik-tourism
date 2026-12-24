#!/usr/bin/env bash
# bash reel/build.sh          final film: 1080x1920, 30 and 60 fps, sound, cover (about 30 min)
# bash reel/build.sh preview  half size, 30 fps, with sound (about 6 min)
# Needs: node + Playwright (preinstalled in the cloud session), ffmpeg, python3. Everything else is installed here. Run long builds in the background.
set -euo pipefail
cd "$(dirname "$0")"; R=renders; mkdir -p $R final; Q=${1:-final}
command -v fluidsynth >/dev/null && [ -f /usr/share/sounds/sf3/MuseScore_General_Full.sf3 ] && [ -d /usr/share/sonic-pi/samples ] || (apt-get update -qq && apt-get install -y -qq --no-install-recommends fluidsynth musescore-general-soundfont sonic-pi-samples)
python3 -c "import numpy,scipy,PIL,mido,pyloudnorm" 2>/dev/null || pip install -q numpy scipy Pillow mido pyloudnorm
if ! curl -sf http://127.0.0.1:8123/reel/dot2/film.html >/dev/null; then (cd .. && exec python3 -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1) & S=$!; trap "kill $S" EXIT; sleep 1; fi
python3 dot2/bake.py; python3 dot2/cues.py; END=$(python3 -c "import json;print(json.load(open('data/cues.json'))['END'])")
python3 dot2/score.py; python3 dot2/sfx.py; python3 dot2/master.py
film(){ # scale fps out : two halves side by side (more jobs run out of memory)
  local n=$((END*$2/30)); local h=$((n*45/100)); node dot2/render.js $1 $R/a 0 $h $2 & local p=$!; node dot2/render.js $1 $R/b $h $n $2; wait $p
  rm -rf $R/f; mkdir $R/f; ln $R/a/* $R/b/* $R/f/; python3 dot2/join.py $R/f $R/silent.mp4 $2; rm -rf $R/a $R/b $R/f
  ffmpeg -y -loglevel error -i $R/silent.mp4 -i $R/mix-final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -t $(python3 -c "print($END/30)") -movflags +faststart "$3"; python3 dot2/qa.py "$3"; }
if [ "$Q" = preview ]; then film .5 30 $R/preview.mp4; else node dot2/cover.js; film 1 30 $R/reel-instagram.mp4; film 1 60 $R/reel-60fps.mp4; fi
echo "done: look at $R/*-sheet.jpg before you send anything"
