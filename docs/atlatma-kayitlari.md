# Atlatma kayıtları

## Deneme 1: eşik altı parola denemesi (kendi provam, 24.12.2026)
Bu bir öz testtir; Gün 6'daki akran atlatması değildir.

| Alan | Kayıt |
|---|---|
| Zaman | 24.12.2026 18:00:05 (başarılı giriş) |
| Teknik | 3 hatalı denemeden sonra doğru parola, kaynak 172.30.0.50 |
| v1 sonucu | `success_after_failures` çıkmadı; yalnızca `unknown_source_ip` (medium) |
| Neden | Eşik 10 dakikada 5, 24 saatte 10 hata |
| Yama (v2) | `failures_then_unknown_ip` (high): bilinmeyen IP ve 24 saatte en az 3 hata |
| Kalan açık | 3'ten az hata veya bilinen IP'den eşik altı deneme |

## Deneme 2-4: sentetik loglarla öz test (25.12.2026)
Canlı lab'da değil, `src/yanlis_negatif.py` içindeki üretilmiş loglarla yapıldı.

| Teknik | Sonuç | Açıklama |
|---|---|---|
| Kaynak IP değiştirme | Yakalandı | Hatalar hesaba göre de sayılır |
| Saatte bir deneme | Yakalandı | `failures_then_unknown_ip` |
| 13 saatte bir deneme | Atlatıldı (yalnızca medium) | 24 saatlik pencerede en fazla 1 eski hata kalır |

**Yama (v3):** Giriş başarılı olmasa da deneme dalgası `brute_force_attempt` ile bildirilir.
**Açık kalan:** Çok yavaş deneme; daha uzun pencere gerektirir ve yanlış pozitifi artırabilir.
