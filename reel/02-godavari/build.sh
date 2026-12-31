#!/bin/bash
# bash build.sh voice <take.json>  : new voice only, the picture is kept (about 1 minute)
# bash build.sh film               : draw all frames again (about 3 minutes), then join
set -e; cd "$(dirname "$0")"; mkdir -p renders
if [ "$1" = voice ]; then python3 voice.py "$2"; python3 sound.py; bash join.sh; exit; fi
python3 -m http.server 8124 >/dev/null 2>&1 & S=$!; trap "kill $S" EXIT; sleep 1; node render.js 4; bash join.sh
