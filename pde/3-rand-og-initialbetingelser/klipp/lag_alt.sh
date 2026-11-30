# Lager hele film 3 fra 5-minuttersbitene av opptaket (k00–k03, fra _arbeidsfiler/pde3 på Macen).
# Bruk: bash lag_alt.sh <mappe med kNN.mkv og lyd16k.wav> <arbeidsmappe>
set -e
SRC=$1; W=$2; V=/home/claude/videoer/pde/3-rand-og-initialbetingelser; VT=/home/claude/videoer/_verktoy
mkdir -p $W; cd $W
[ -f opptak_v.mkv ] || { python3 $V/klipp/lag_biter.py $SRC/lyd16k.wav $SRC b
  python3 -c "import json,os;f=json.load(open('filer.json'));json.dump([os.path.abspath(x) for x in f],open('filer.json','w'))"
  python3 $V/klipp/sett_opptak.py; }
cp kart.json $V/klipp/kart.json
L=$(python3 -c "import json;print(json.load(open('kart.json'))[-1][1])")
python3 $V/klipp/fx.py kart.json
(cd $V && python3 klipp/bygg.py klipp/kart.json $L)
(cd /home/claude/videoer && node _verktoy/lag.js pde/3-rand-og-initialbetingelser render)
python3 $VT/komponer.py --anim $V/3-rand-og-initialbetingelser.mp4 --opptak opptak_v.mkv --ut komp.mp4 --plan $V/klipp/plan.json
bash $V/klipp/sett_film.sh
echo ALT_FERDIG
