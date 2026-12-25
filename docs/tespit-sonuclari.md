# Tespit sonuç tablosu

Kaynak: lab `logs/auth.log`, 24.12.2026. Kaynak IP tüm denemelerde 172.30.0.50.

| # | Senaryo | İlk adım | Alarm anı | Geçen süre | Alarmlar (v3) | v1 farkı |
|---|---|---|---|---|---|---|
| 1 | Geçerli parolayla doğrudan giriş (eski.vpn) | 17:34:36 | 17:34:36 | 0 sn | dormant_account_login (critical), unknown_source_ip (medium) | yok |
| 2 | 5 hatalı deneme, sonra giriş | 17:40:04 | 17:40:49 | yaklaşık 45 sn | 17:40:21'de brute_force_attempt (medium, 17 sn); sonra success_after_failures (critical), unknown_source_ip (medium) | yok |
| 3 | Sık denenen kullanıcı adı (admin) | 17:42:00 | 17:42:00 | 0 sn | signature_common_username (low) | yok |
| 4 | 3 hatalı deneme, sonra giriş | 17:59:24 | 18:00:05 | yaklaşık 41 sn | failures_then_unknown_ip (high), unknown_source_ip (medium) | yalnızca unknown_source_ip (medium) |

**Hangi adımda:** İlk erişim (Initial Access), veri sızdırma ve şifreleme aşamalarından önce.

## Süre nasıl hesaplandı
Süre, senaryonun ilk log satırı ile alarmı üreten log satırı arasındaki farktır. Araç canlı izlemez; alarm, araç çalıştırıldığında görülür.

## Yanlış pozitif / yanlış negatif
Yanlış pozitif ölçümü `python src/yanlis_pozitif.py` ile yapılır: 4 hafta, 5 kullanıcı, sentetik ve saldırısız trafik.

| Ölçüm | Sonuç |
|---|---|
| Meşru başarılı giriş | 103 |
| Alarm alan giriş | 3 (%2,9) |
| off_hours_login | 1 (fazla mesai) |
| unknown_source_ip | 2 (evden bağlanma) |
| failures_then_unknown_ip | 1 (evden, parolasını 3 kez yanlış yazan kullanıcı) |

- **Sınır:** Veri sentetiktir. Üç zor durum (fazla mesai ve iki evden bağlanma) elle eklendi; oran bu varsayımlara bağlıdır, gerçek kurum oranı değildir.
- **v2'nin bedeli:** `failures_then_unknown_ip`, parolasını unutan meşru bir kullanıcıyı da `high` seviyede işaretler.
- **Yanlış negatif:** v1, senaryo 4'teki parola denemesini yakalamadı; yalnızca bilinmeyen IP uyarısı verdi.

## Yanlış negatif ölçümü (`python src/yanlis_negatif.py`, v3)

| Senaryo (sentetik log) | Alarm |
|---|---|
| Hızlı deneme ve giriş | brute_force_attempt, success_after_failures, unknown_source_ip |
| Başarısız kalan deneme | brute_force_attempt |
| IP değiştirerek deneme | brute_force_attempt, success_after_failures, unknown_source_ip |
| Yavaş deneme (saatte bir) | failures_then_unknown_ip, unknown_source_ip |
| Çok yavaş (13 saatte bir) | yalnızca unknown_source_ip |
| Çalınmış parola, uyuyan hesap | dormant_account_login, unknown_source_ip |
| Çalınmış parola, yabancı IP | unknown_source_ip |
| Çalınmış parola, bilinen IP, mesai içi | **kaçırıldı** |

- **Hiç alarm üretmeyen:** 8 senaryonun 1'i (%12,5).
- **High/critical alarm üretmeyen:** 8 senaryonun 4'ü (%50).
- **Sınır:** Senaryoları biz seçtik; oranlar bu seçime bağlıdır.

## Not
Senaryo 4'te 24 saatlik sayaç, senaryo 2'deki 5 hatayı da içerir (toplam 8). v2 kuralının yalnızca 3 hatayla çalıştığı `samples/slow.log` testiyle ayrıca doğrulandı.
