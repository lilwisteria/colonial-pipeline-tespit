# Geri Dön ve Durdur: Colonial Pipeline

SSH `auth.log` kayıtlarında ele geçirilmiş hesap kullanımını arayan tespit aracı. Yalnızca izole lab içindir.

## Demo

<div align="center">

https://github.com/user-attachments/assets/1a230449-41df-4737-b2b4-043f0234ffae

</div>

![Temsili demo animasyonu](demo/demo.gif)

## Mimari

`attacker` -> `target` (SSH) -> `logserver` (rsyslog) -> `logs/auth.log` -> `detector.py` -> JSON alarm

Log sunucusu ayrı bir ağdadır; saldırgan ona doğrudan erişemez.

## Klasör yapısı

| Klasör | İçerik |
|---|---|
| `src/` | Tespit aracı, baseline ve ölçüm betikleri |
| `lab/` | Docker imajı ve rsyslog ayarları |
| `tests/`, `samples/` | Otomatik testler ve örnek loglar |
| `logs/` | Lab'dan toplanan ham kayıtlar |
| `docs/` | Olay analizi, tasarım, sonuçlar, atlatma kayıtları, rapor, sunum |
| `demo/` | Ekran kaydı ve temsili animasyon |

## Kurulum
Python 3.10+ ve Docker gerekir.

    docker compose up -d --build

## Kullanım

    python src/detector.py --input logs/auth.log
    python -m unittest -v
    python src/yanlis_pozitif.py
    python src/yanlis_negatif.py

Her alarm tek satır JSON olarak yazılır. Saldırı adımları: [docs/saldiri-adimlari.md](docs/saldiri-adimlari.md).

## Kurallar

| Kural | Tür | ATT&CK | Gerekçe |
|---|---|---|---|
| dormant_account_login | davranış | T1078 | Gerçek olayda eski bir VPN profili kullanıldı |
| unknown_source_ip | davranış | T1133 | Hesap daha önce görülmeyen bir adresten giriyor |
| off_hours_login | davranış | T1078 | 08:00-19:00 dışında giriş |
| success_after_failures | eşik | T1110 | 10 dk'da 5 veya 24 saatte 10 hatadan sonra başarı (hesaba veya IP'ye göre) |
| failures_then_unknown_ip | davranış (v2) | T1110 | Eşik altı deneme + bilinmeyen IP |
| brute_force_attempt | eşik (v3) | T1110 | Başarı olmasa da 10 dk'da 5 veya 24 saatte 10 hata |
| signature_common_username | imza | T1110 | Sık denenen kullanıcı adları |

## Bilinen sınırlamalar
- `src/baseline.json` elle hazırlanmış senaryo verisidir.
- 24 saatte 3'ten az hata yapan veya bilinen IP'den 10'un altında deneyen saldırgan hata sayımına takılmaz.
- Sayımlar yalnızca verilen log dosyasıyla sınırlıdır; araç canlı akışı izlemez.
- Bilinen IP'den, mesai içinde, aktif hesapla yapılan giriş alarm üretmez.
