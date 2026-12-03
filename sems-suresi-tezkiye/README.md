# Şəms surəsi — təzkiyə (nəfsin bağı)

İstifadəçinin danışan videosu: Allah Qurani-Kərimdə niyə and içir, Şəms surəsindəki on bir and və
«Qəd əfləhə mən zəkkaha» — nəfsi təmizləmək bağbanın bağı alaqdan təmizləməsinə bənzədilir.
**Səs bütün video boyu orijinaldır**; söhbətin bəzi yerlərində görüntü mövzuya uyğun AI kadrları ilə əvəz olunur
(Quran, günəş, ay, təmiz su, bağban, alaq, bağda oturan oğlan). AI kadrlarının üstündə orijinal üslubda altyazı var.

- Müddət: 1 dəq 55 san · 1080×1920 (9:16), 30 fps, H.264, səs ~−16 LUFS
- Hazır video: `out/sems-suresi-tezkiye.mp4`

| Vaxt (san) | Söz | Kadr |
|---|---|---|
| 14,7–19,3 | «ən çox and içdiyi surə hansıdır?» | c1 Quran |
| 25,0–28,7 | «And olsun günəşə, onun şüasına» | c2 günəş |
| 28,7–32,6 | «çıxmaqda olan aya» | c3 ay |
| 45,6–53,1 | «özünü təzkiyə edən, təmizləyən» | c4 bulaq suyu (yavaş) |
| 74,6–80,3 | «bir bağdır…» | orijinal bağ kadrı |
| 80,3–86,2 | «bağban nəzarət edir, suluyur» | c6, c7 bağban |
| 89,3–94,6 | «otlar, ələflər, tikanlar çıxır» | c5 alaq |
| 94,7–100,0 | «onları aradan qaldırmaq» | c8 alaq çıxarılır |
| 100,1–106,0 | «qəlbimiz, ruhumuz o bağ kimidir» | c10 bağda oğlan |
| 109,8–111,9 | «ot-ələfləri çıxarmalıyıq» | c9 kök ilə tikan |

## Yenidən render

1. `src/original.mp4` (istifadəçinin videosu) və `clips/c1…c10.mp4` (linklər `SOURCES.md`-də) yerinə qoyulur.
2. `./assemble.sh` (ffmpeg + libass). Vaxtlar `broll.txt`-də, altyazılar `captions.txt`-də; şrift `fonts/` (Inter ExtraBold Italic, OFL).
