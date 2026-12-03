#!/usr/bin/env bash
# «Şəms surəsi — təzkiyə» — istifadəçinin danışan videosu + mövzuya uyğun AI kadrları.
# Səs bütün video boyu orijinaldır; AI kadrları yalnız görüntünü əvəz edir (broll.txt).
# Girişlər: src/original.mp4 (istifadəçinin videosu), clips/c*.mp4 (bax SOURCES.md).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build out

# 1) ASS altyazı faylı (captions.txt → build/caps.ass), Inter ExtraBold Italic
python3 - <<'PY'
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
rows=[l.split(None,2) for l in open('captions.txt',encoding='utf-8') if l.strip() and not l.startswith('#')]
out=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","",
"[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: C,Inter ExtraBold,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,1,0,0,100,100,0,0,1,3,4,5,60,60,0,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a,b,t in rows:
    out.append(f"Dialogue: 0,{ts(float(a))},{ts(float(b))},C,,0,0,0,,{{\\pos(540,1310)\\fad(80,60)}}{t.strip()}")
open('build/caps.ass','w',encoding='utf-8').write("\n".join(out)+"\n")
PY

# 2) Filtr qrafı: orijinal 1080×1920-yə, hər AI klipi öz vaxtında üstünə
inputs=(-i src/original.mp4)
fc="[0:v]scale=1080:-2:flags=lanczos,crop=1080:1920,setsar=1,fps=30[b0];"
i=1; prev=b0
while read -r c cs a b sp; do
  [[ -z "$c" || "$c" == \#* ]] && continue
  inputs+=(-i "clips/$c.mp4")
  d=$(python3 -c "print(round(($b-$a)*$sp+0.05,3))")
  fc+="[$i:v]trim=start=$cs:duration=$d,setpts=(PTS-STARTPTS)/$sp+$a/TB,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30[v$i];"
  fc+="[$prev][v$i]overlay=enable='between(t,$a,$b)':eof_action=pass[b$i];"
  prev=b$i; i=$((i+1))
done < broll.txt
fc+="[$prev]subtitles=build/caps.ass:fontsdir=fonts[vout];[0:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]"

ffmpeg -v error -y "${inputs[@]}" -filter_complex "$fc" -map "[vout]" -map "[aout]" \
  -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart \
  -t 115.1 out/sems-suresi-tezkiye.mp4
echo "Hazır: out/sems-suresi-tezkiye.mp4"
