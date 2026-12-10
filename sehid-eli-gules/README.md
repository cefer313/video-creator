# Şəhid Əli: yarımfinal

Şəhid Əlinin xeyirxahlığı haqqında bədii canlandırma (Instagram Reels). Dostlar yığışıb; Rəşad Əli ilə necə
tanış olduqlarını danışmaq istəyir, Əli isə hər dəfə mülayimcəsinə sözü dəyişir. Ertəsi gün Rəşad dosta
danışır: 74 kq yarımfinalında ayağı zədəli idi, Əli onun ayağına yaxınlaşmadı, tam gücü ilə güləşmədi və
uduzdu. Sonda Əlinin başqalarına köməyi və diktorun yekun sözü.

- Fayl: `out/sehid-eli-gules.mp4`
- Format: 1080×1920 (9:16), 30 fps, H.264 `yuv420p`, `+faststart`, AAC, səs ≈ −16 LUFS
- Müddət: 92 san, 17 klip
- Görüntü: istifadəçinin Əli şəklindən realist portret → 17 səhnə kadrı (`gpt_image_2_6`) → Kling 3.0 Pro klipləri
- Səs: ElevenLabs (Əli — Ian, Rəşad — Evan, dost — Jasper, diktor — Desmond), musiqi numpy ilə sintez
- Altyazılar: Inter Bold (ASS, libass), danışanın adı ilə
- Xərc: ~198 Higgsfield krediti (şəkillər ~28, kliplər ~166, səslər ~4)

Qeydlər:
- «Dadaş, çayın soyudu. Al, iç.», «Yox, qoy deyim. O gün...», «Sonra, dadaş, sonra. Başqa söhbət edək.»,
  «Dünən axıra qədər danışa bilmədin...» — səhnələri birləşdirmək üçün əlavə olunmuş qısa sətirlərdir.
- Rəşadın monoloqundakı «O, gülümsəyib "Baş üstə, dadaş" dedi» cümləsi əvəzinə xatirədə Əli bu sözü özü deyir.
- Rəqibin adı (Rəşad) şərtidir — ssenaridə adı verilməyib.
- Sonda «bədii canlandırma» yazısı var.

## Fayllar

- `make_subs.py` — dialoq mətnləri, vaxtları və altyazılar (`build/subs.ass`).
- `assemble.sh` — montaj: kəsiklər, sürət, keçidlər, xatirə rəngi, səs qarışığı, loudnorm.
- `synth_music.py` — fon musiqisi. `audio/` — promptlar, linklər.

## Yenidən render

Klipləri və səsləri `SOURCES.md`-dəki kimi endir, sonra `bash assemble.sh`.
