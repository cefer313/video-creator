#!/usr/bin/env python3
"""Altyazılar (ASS, Inter Bold — Azərbaycan hərfləri, böyük Ə daxil) → build/subs.ass.
Vaxtlar assemble.sh-dəki səs vaxtları ilə eynidir (VOICES). Uzun sətirlər hissələrə bölünür,
hər hissənin vaxtı simvol sayına görə paylanır."""
import os, subprocess

os.makedirs('build', exist_ok=True)

# (fayl, başlanğıc san, danışan, mətn; « | » — altyazı hissələrinin sərhədi)
VOICES = [
    ('v01', 4.4, 'Rəşad', 'Biz 74 kiloqram çəki dərəcəsi üzrə | klublararası güləş turnirinin | yarımfinalında tanış olduq...'),
    ('v02', 10.6, 'Əli', 'Dadaş, çayın soyudu. Al, iç.'),
    ('v03', 13.2, 'Rəşad', 'Yox, qoy deyim. O gün...'),
    ('v04', 15.8, 'Əli', 'Sonra, dadaş, sonra. | Başqa söhbət edək.'),
    ('v05', 21.6, 'Dost', 'Dünən axıra qədər danışa bilmədin. | Əli ilə necə tanış olmusunuz?'),
    ('v06', 27.0, 'Rəşad', 'Mən yarımfinal yarışında | Əlinin rəqibi idim. | Öncəki yarışlarda ayağım zədələnmişdi, | yaxşı güləşə bilmirdim.'),
    ('v07', 34.6, 'Rəşad', 'Döşəyə çıxandan sonra Əliyə dedim ki, | ayağım zədələnib, diqqətli olsun.'),
    ('v08', 38.9, 'Rəşad', 'Dost, ayağım zədələnib. | Lütfən, diqqətli ol.'),
    ('v09', 42.6, 'Əli', 'Baş üstə, dadaş.'),
    ('v10', 46.0, 'Rəşad', 'Yarış başlayanda sağ ayaq fəndində | peşəkar olduğunu bilirdim. | Amma o, heç vaxt ayağıma yaxınlaşmadı. | Heç ciddi şəkildə güləşmədi də.'),
    ('v11', 56.8, 'Rəşad', 'Mən isə... namərdcəsinə | onun arxasını yerə vurdum.'),
    ('v12', 70.6, '', 'Şəhid Əli iyirmi beş illik ömrü boyu | insanların könlünü almağa çalışırdı. | Başqalarını sevindirmək üçün bəzən | öz rahatlığından, hətta məşhurluğundan da keçirdi. | O, insanların sevincini | Allahın razılığı üçün istəyirdi. | Allahın və İmam Mehdinin (ə) razı qalmadığı bir işi | isə hamı istəsə belə, görmürdü.'),
]


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', f'audio_src/{f}.mp3']).decode())


def ts(s):
    h = int(s // 3600); m = int(s % 3600 // 60); x = s % 60
    return f'{h}:{m:02d}:{x:05.2f}'


def wrap(text, n=30):
    """Uzun hissəni iki sətrə böl (ən yaxın boşluqda)."""
    if len(text) <= n:
        return text
    mid = len(text) // 2
    i = min((i for i, c in enumerate(text) if c == ' '), key=lambda i: abs(i - mid))
    return text[:i] + r'\N' + text[i + 1:]


head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,2,2,70,70,330,1
Style: Who,Inter,40,&H0080D8FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,3,1,2,70,70,330,1
Style: Cap,Inter,50,&H00E6F0FF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,6,0,1,3,1,8,70,70,260,1
Style: Title,Inter,92,&H00DCF4FF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,2,0,1,4,3,8,70,70,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for f, st, who, text in VOICES:
    parts = [p.strip() for p in text.split('|')]
    d = dur(f)
    tot = sum(len(p) for p in parts)
    t = st
    for p in parts:
        pd = d * len(p) / tot
        end = t + pd + (0.25 if p is parts[-1] else 0.0)
        label = (r'{\fs40\c&H80D8FF&}' + who + r'\N{\r}') if who else ''
        ev.append(f'Dialogue: 0,{ts(t)},{ts(end)},Sub,,0,0,0,,{label}{wrap(p)}')
        t += pd

# Səhnə yazıları
ev.append(r'Dialogue: 0,0:00:21.00,0:00:24.50,Cap,,0,0,0,,{\fad(400,400)}Ertəsi gün')
ev.append(r'Dialogue: 0,0:00:31.00,0:00:34.40,Cap,,0,0,0,,{\fad(400,400)}Yarımfinal · 74 kq')
ev.append(r'Dialogue: 0,0:01:26.50,0:01:32.00,Title,,0,0,0,,{\fad(900,600)}Şəhid Əli\N{\fs44\b0}(bədii canlandırma)')

open('build/subs.ass', 'w', encoding='utf-8').write(head + '\n'.join(ev) + '\n')
print('build/subs.ass', len(ev))
