# Lager hele film 4 fra bitene (opptak_v.mkv, opptak_lyd.wav, kart.json må finnes i arbeidsmappa).
# Bruk: UT=… bash lag_alt.sh <arbeidsmappe>
set -e
W=$1; V=/home/claude/videoer/pde/4-endelige-differanser; VT=/home/claude/videoer/_verktoy
cd $W; cp kart.json $V/klipp/kart.json
L=$(python3 -c "import json;print(json.load(open('kart.json'))[-1][1])")
python3 $V/klipp/fx.py kart.json
(cd $V && python3 klipp/bygg.py klipp/kart.json $L)
(cd /home/claude/videoer && node _verktoy/lag.js pde/4-endelige-differanser render)
python3 $V/klipp/lag_plan.py .
python3 $VT/komponer.py --anim $V/4-endelige-differanser.mp4 --opptak opptak_v.mkv --ut komp.mp4 --plan $V/klipp/plan.json
python3 $V/klipp/overgang.py komp.mp4 kompK.mp4
bash $V/klipp/sett_film.sh
echo ALT_FERDIG
