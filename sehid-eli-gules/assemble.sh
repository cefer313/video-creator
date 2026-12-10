#!/usr/bin/env bash
# «Şəhid Əli — güləş» — montaj (~92 san, 1080×1920, 30 fps). Kliplər: clips/*.mp4 (bax SOURCES.md)
# Səslər: audio_src/v*.mp3 (ElevenLabs), musiqi: synth_music.py, altyazılar: make_subs.py
set -euo pipefail
cd "$(dirname "$0")"
[ -f audio_src/music.wav ] || python3 synth_music.py
python3 make_subs.py
mkdir -p out build/seg

# 1) Video: klip, başlanğıc, uzunluq (mənbədə), sürət əmsalı (1.6 = 1.6 dəfə yavaş), keçid
#    keçid: - yox, b = qaradan açılır, w = ağ işıqla açılır (xatirəyə keçid), o = sonda qaralır
SEGS=(
 "c01 0 4.5 1 b"   "c02 0 5.0 1 -"   "c03 0 5.0 1 -"   "c04 0 5.0 1.2 o"
 "c05 0 5.0 1 b"   "c06 0 5.0 1 -"
 "c07 0 2.625 1.6 w" "c08 0 7.0 1 -"  "c09 0 4.0 1 -"   "c10 0 6.0 1 -"
 "c11 0 4.5 1 -"   "c12 0 5.0 1 -"   "c13 0 4.5 1 -"
 "c14 0 4.5 1 w"   "c15 0 6.0 1 -"   "c16 0 6.0 1 -"   "c17 0 10.0 1 -"
)
: > build/list.txt
for s in "${SEGS[@]}"; do
  read -r n ss d k tr <<<"$s"
  od=$(python3 -c "print(round($d*$k,3))")
  vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=$k*PTS,fps=30,setsar=1"
  case $tr in
    b) vf="$vf,fade=in:st=0:d=0.5" ;;
    w) vf="$vf,fade=in:st=0:d=0.45:color=white" ;;
    o) vf="$vf,fade=out:st=$(python3 -c "print($od-0.5)"):d=0.5" ;;
  esac
  # Xatirə (c07–c13): bir az isti və yumşaq
  case $n in c07|c08|c09|c10|c11|c12|c13) vf="$vf,eq=saturation=0.85:gamma=1.03,colorbalance=rm=0.04:bm=-0.04,vignette=PI/5" ;; esac
  ffmpeg -nostdin -v error -y -ss "$ss" -i "clips/$n.mp4" -t "$d" -an -vf "$vf" -t "$od" \
    -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p "build/seg/$n.mp4"
  echo "file 'seg/$n.mp4'" >> build/list.txt
done
ffmpeg -nostdin -v error -y -f concat -safe 0 -i build/list.txt -c copy build/video_raw.mp4
TOT=$(ffprobe -v error -show_entries format=duration -of csv=p=0 build/video_raw.mp4)
echo "Video uzunluğu: $TOT"

# 2) Altyazılar + sonda qaralma
ffmpeg -nostdin -v error -y -i build/video_raw.mp4 \
  -vf "ass=build/subs.ass:fontsdir=/usr/share/fonts/opentype/inter,fade=out:st=$(python3 -c "print($TOT-1.6)"):d=1.6,format=yuv420p" \
  -c:v libx264 -profile:v high -crf 21 -maxrate 6M -bufsize 12M -preset slow build/video.mp4

# 3) Səs: dialoqlar (vaxtlar make_subs.py-dakı VOICES ilə eyni) + musiqi (danışıq altında alçalır)
A=audio_src
T=(4.4 10.6 13.2 15.8 21.6 27.0 34.6 38.9 42.6 46.0 56.8 70.6)
IN=""; F=""; MIX=""
for i in $(seq 1 12); do
  n=$(printf "v%02d" $i); IN="$IN -i $A/$n.mp3"
  ms=$(python3 -c "print(int(${T[$((i-1))]}*1000))")
  ex=""; [ $i = 8 ] || [ $i = 9 ] && ex=",aecho=0.8:0.5:40:0.18"   # xatirədəki sözlər — azca əks-səda
  F="$F[$i]aresample=48000,volume=1.0$ex,adelay=$ms|$ms[v$i];"; MIX="$MIX[v$i]"
done
ffmpeg -nostdin -v error -y -i $A/music.wav $IN -filter_complex "\
$F${MIX}amix=inputs=12:normalize=0:duration=longest,apad=whole_dur=$TOT,asplit=2[vo][sc];\
[0]volume=0.55,afade=in:d=2[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=600[md];\
[md][vo]amix=inputs=2:normalize=0:duration=first,atrim=0:$TOT,afade=out:st=$(python3 -c "print($TOT-3)"):d=3,\
loudnorm=I=-15:TP=-1.5:LRA=11[a]" -map "[a]" -ar 48000 -c:a aac -b:a 192k build/audio.m4a

# 4) Birləşdir
ffmpeg -nostdin -v error -y -i build/video.mp4 -i build/audio.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart out/sehid-eli-gules.mp4
echo "Hazır: out/sehid-eli-gules.mp4"
