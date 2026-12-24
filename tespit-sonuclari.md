# Tespit sonuç tablosu

Kaynak: lab `logs/auth.log`, 24.12.2026. Kaynak IP tüm denemelerde 172.30.0.50.

| # | Senaryo | İlk adım | Alarm anı | Geçen süre | Alarmlar (v2) | v1 farkı |
|---|---|---|---|---|---|---|
| 1 | Geçerli parolayla doğrudan giriş (eski.vpn) | 17:34:36 | 17:34:36 | 0 sn | dormant_account_login (critical), unknown_source_ip (medium) | yok |
| 2 | 5 hatalı deneme, sonra giriş | 17:40:04 | 17:40:49 | yaklaşık 45 sn | success_after_failures (critical), unknown_source_ip (medium) | yok |
| 3 | Sık denenen kullanıcı adı (admin) | 17:42:00 | 17:42:00 | 0 sn | signature_common_username (low) | yok |
| 4 | 3 hatalı deneme, sonra giriş | 17:59:24 | 18:00:05 | yaklaşık 41 sn | failures_then_unknown_ip (high), unknown_source_ip (medium) | yalnızca unknown_source_ip (medium) |

**Hangi adımda:** İlk erişim (Initial Access), veri sızdırma ve şifreleme aşamalarından önce.

## Süre nasıl hesaplandı
Süre, senaryonun ilk log satırı ile alarmı üreten log satırı arasındaki farktır. Araç canlı izlemez; alarm, araç çalıştırıldığında görülür.

## Yanlış pozitif / yanlış negatif
- **Yanlış pozitif:** `samples/clean.log` üzerinde 0 alarm. Bu örnek yalnızca 1 hatalı ve 1 başarılı girişten oluşur.
- **Lab logu:** Normal kullanıcı trafiği içermediği için gerçek bir yanlış pozitif oranı ölçülemedi.
- **Yanlış negatif:** v1, senaryo 4'teki parola denemesini yakalamadı; yalnızca bilinmeyen IP uyarısı verdi.

## Not
Senaryo 4'te 24 saatlik sayaç, senaryo 2'deki 5 hatayı da içerir (toplam 8). v2 kuralının yalnızca 3 hatayla çalıştığı `samples/slow.log` testiyle ayrıca doğrulandı.
