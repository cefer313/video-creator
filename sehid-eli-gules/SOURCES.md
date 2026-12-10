# Mənbələr — «Şəhid Əli: yarımfinal»

Kliplər, səslər və musiqi repoda saxlanmır. Yenidən render üçün endir ("iphone" mühiti lazımdır):

```bash
B=https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks
mkdir -p clips audio_src
while read n f; do curl -sf -o clips/$n.mp4 $B/$f; done < audio/clip_urls.txt
while read n w f; do curl -sf -o audio_src/$n.mp3 $B/$f; done < audio/voice_urls.txt
bash assemble.sh
```

## Şəkillər (GPT Image 2.6, keyfiyyət high, 9:16)

- İstifadəçinin Əli şəkli: Higgsfield media `d8a17c2e-a13e-472e-a175-f57b574b34c5`.
- Əsas portretlər: Əli `612d000e-067a-4fca-8cf7-c13cdfd7b8fd` (istifadəçinin şəklinə istinadla),
  Rəşad (rəqib) `eb5defaa-0d63-4877-aba6-f534d2afb3d8`, dost `a6ffe761-d1d6-4c4e-adb8-0fed995cd6f4`.
- Səhnə kadrları portretlərə istinadla; promptlar `audio/img_requests.json`-da
  (f05 və f12 sonradan yenidən yaradılıb: f05 bölünmüş kadr idi, f12-də güləşçi kameraya baxırdı).
  Fayllar `audio/img_urls.txt`, JPG nüsxələr `frames/`.

| Kadr | Fayl |
|---|---|
| f01 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175147_4b7d5f76-017c-4c44-9d5d-aaacb3b0df9d.png |
| f02 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175156_ee6512b2-5c2b-4f4e-9f3d-a8840d17446a.png |
| f03 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175144_20bfdea6-68c1-422d-9b58-2ed852964a47.png |
| f04 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175147_195a1d51-6759-4bfd-ae7b-c5b18d775e43.png |
| f05 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175402_bd2921d2-e616-4413-be3c-eff526b11130.png |
| f06 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175155_9abd7a3f-1fa5-4a1c-8543-18bfa03222b3.png |
| f07 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175150_b1251d3f-36f8-48c6-bdef-35a8a6395921.png |
| f08 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175148_926e627a-d435-4646-8b86-7d2be0999e53.png |
| f09 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175144_43004250-1cf6-43e3-879b-3f987dd660ab.png |
| f10 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175143_4c71df72-ee8f-415e-9e6c-3060a3093946.png |
| f11 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175146_30d4d185-6a01-49c5-a9a1-f517724afe69.png |
| f12 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175358_3cff9de1-2bbd-4c4c-935d-4c0aae1f336c.png |
| f13 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175203_e02973ef-18be-4bd0-9240-d3d93e536e4e.png |
| f14 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175159_99b097c6-aff3-4b42-b215-0523100bb0cd.png |
| f15 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175207_60ef2b3c-14bd-4f75-912a-3ac2debe8536.png |
| f16 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175201_1c0a24ca-04e4-4bdb-a604-21cf59284efc.png |
| f17 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175202_21deca3c-b7a9-4866-95ad-4a23dadbd975.png |

## Video klipləri

Kling 3.0 Pro (`kling3_0`, mode pro, sound off, 9:16), başlanğıc kadr = uyğun `fNN`.
Uzunluqlar: c08 7 san, c10/c15/c16 6 san, c17 10 san, qalanları 5 san.

| Klip | Fayl |
|---|---|
| c01 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175404_6258a9a5-339e-4ccb-b31d-964933d39495.mp4 |
| c02 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175407_7006248a-e6a8-4f80-b751-48a752fa2023.mp4 |
| c03 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175404_382769ae-7cee-4484-bda5-45d6b2f1e398.mp4 |
| c04 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175405_383cce5a-0729-4d76-95db-6df04180555b.mp4 |
| c05 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175518_b75eec3e-5e04-46df-81f7-e0dec79db79c.mp4 |
| c06 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175404_6de295ac-368f-4911-a22d-ba0ca7c8f2dd.mp4 |
| c07 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175404_68748642-8cfc-4941-a1dc-fca9d1c9cf54.mp4 |
| c08 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175517_e4a14274-ebaa-4669-9cd0-bab43d0f8e63.mp4 |
| c09 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175619_5f30bec8-5687-43c1-a770-c195ff843db9.mp4 |
| c10 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175619_92f93602-0f90-467b-ac68-9b84c1051d8c.mp4 |
| c11 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175620_bdbc6595-9ca2-4a41-9d14-a4497e3b97bb.mp4 |
| c12 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175619_a39d4b59-256d-4e8a-80c0-9eef1b3c29a1.mp4 |
| c13 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175619_891f3e04-4e10-49d3-871a-87d6855b43ec.mp4 |
| c14 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175620_a78bc7cf-4770-4b3f-a3b5-9648bc4e59e8.mp4 |
| c15 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175710_4692460f-7883-4110-9e4e-af24c94863e5.mp4 |
| c16 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175818_a48d5d70-f9b5-463b-9fb2-4d8b34eda534.mp4 |
| c17 | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175819_ac91d2be-bf6b-4270-8f5a-c37eea6927ec.mp4 |

## Səslər

ElevenLabs (`text2speech_v2`, variant `elevenlabs`): Əli — Ian, Rəşad — Evan, dost — Jasper, diktor — Desmond.
Mətnlər və vaxtlar: `make_subs.py` (`VOICES`).

| Sətir | Kim | Fayl |
|---|---|---|
| v01 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175232_29606f1f-2c22-4069-ba6a-4a79cf3ef477.mp3 |
| v02 | ali | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_aa23f55f-aca7-405f-a760-74a08778b796.mp3 |
| v03 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_c822c1b5-12de-442e-85b7-17919cf15d38.mp3 |
| v04 | ali | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175301_219bac57-d25d-49ef-b345-153a30f4c890.mp3 |
| v05 | dost | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_b7bdbb1e-43d3-4026-89de-3d40532821c8.mp3 |
| v06 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175301_81715ed7-36b4-4e16-b0fc-43def35fb4de.mp3 |
| v07 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175301_b2fca14a-8e82-4149-80ac-33b46fa4b02a.mp3 |
| v08 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175226_bb3a9328-001d-4d70-9134-50713108519d.mp3 |
| v09 | ali | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_f7076c45-95a1-4477-a171-1520018bd60d.mp3 |
| v10 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_d17d81ea-8579-4552-a901-edff09eb2a3c.mp3 |
| v11 | rashad | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_b0064957-a247-4d84-ab6c-22adffd99e3e.mp3 |
| v12 | diktor | https://d8j0ntlcm91z4.cloudfront.net/user_3HqnT53CLO0uoILUhrKkx9491ks/hf_20261210_175225_d24b6431-e8c2-40cc-bae2-bedadd8fdf27.mp3 |

## Musiqi

`synth_music.py` — numpy sintezi (pad + piano-ya bənzər notlar), sözsüz; lisenziya problemi yoxdur.
