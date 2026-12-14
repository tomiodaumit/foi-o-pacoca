#!/bin/bash
# finish.sh Comp FinalName.mp4 : raw render -> find tiled frames -> re-render them (retry once) -> splice -> scan
cd /home/claude/petwhatif
C=$1; OUT=out/$2; RAW=out/raw_$C.mp4; FIX=out/fix_$C; mkdir -p $FIX
BAD=$(python3 -I tools/tiles.py $RAW 2>/dev/null)
if [ -n "$BAD" ]; then
  node tools/rerender.mjs $C $FIX $BAD > /dev/null 2>&1
  python3 -I tools/splice.py $RAW $FIX $OUT $BAD || { node tools/rerender.mjs $C $FIX $BAD > /dev/null 2>&1; python3 -I tools/splice.py $RAW $FIX $OUT $BAD; }
else
  python3 -I tools/splice.py $RAW $FIX $OUT ""
fi
echo "$C tiled-before: [$BAD]"
python3 -I tools/tiles.py $OUT 2>&1 >/dev/null
python3 -I /tmp/flicker.py $OUT
