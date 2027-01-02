#!/bin/bash
# Usage: tests/run.sh NAME         runs tests/NAME.js inside the real game in hidden Chrome
#        SIZE=844,477 tests/run.sh phone1   another window size
#        REAL=1 tests/run.sh speed  uses real time, for measuring frame cost
# Results print here; the full log and a screenshot go to tests/out/.
cd "$(dirname "$0")" || exit 1; T="$PWD"; O="$T/out"; mkdir -p "$O"; n=$1
[ -f "$n.js" ] || { echo "no test called $n"; ls *.js; exit 1; }
PY=${PY:-/Applications/Blender.app/Contents/Resources/5.3/python/bin/python3.13}
CHROME=${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}
{ echo '<script>window.onerror=(m,s,l,c)=>{console.error("ERR "+m+" @"+l+":"+c)};const __w=setInterval(()=>{if(!window.READY)return;clearInterval(__w);try{'; cat lib.js "$n.js"; echo ';document.title="DONE"}catch(e){console.error("EXC "+e.stack.slice(0,600))}},30);</script>'; } > "$O/t_$n.html"
"$PY" -I "$T/../src/build.py" "$O/t_$n.html" "$O/p_$n.html" >/dev/null || exit 1
url="file://${O// /%20}/p_$n.html"
if [ -n "$REAL" ]; then secs=12; set -- ; else secs=70; set -- --virtual-time-budget=90000 --screenshot="$O/$n.png"; fi
rm -rf "$O/chrome_$n"
perl -e 'alarm shift; exec @ARGV' $secs "$CHROME" --headless=new --user-data-dir="$O/chrome_$n" --no-first-run --use-angle=metal --mute-audio --autoplay-policy=no-user-gesture-required --window-size=${SIZE:-1400,800} --enable-logging=stderr --v=0 "$@" "$url" > "$O/$n.log" 2>&1
echo "== $n"; grep -aA3 "CONSOLE" "$O/$n.log" | sed 's/^.*CONSOLE:[0-9]*\] //; s/, source: .*//' | grep -vE "^--$|ERROR:|WARNING:|AudioContext|bytes written" | cut -c1-1200 | head -40
