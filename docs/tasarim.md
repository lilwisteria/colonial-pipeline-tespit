# Araç Tasarımı: Colonial Pipeline SSH tespit aracı

## Amaç
Ele geçirilmiş bir hesapla yapılan girişi, saldırının ilk adımında (veri çalınmadan önce) yakalamak.

## Veri kaynağı
Hedef sunucu kimlik doğrulama kayıtlarını rsyslog ile ayrı bir log sunucusuna gönderir; araç oradaki `logs/auth.log` dosyasını okur. Log sunucusu saldırganın ağında değildir; hedefteki yerel kayıtlar silinse de kopya kalır. Lab'da VPN yerine MFA'sız SSH kullanılır. Araç dosyayı sonradan okur, canlı akışı izlemez.

## Mimari

```mermaid
flowchart LR
    A[attacker<br/>172.30.0.50] -->|SSH| T[target<br/>172.30.0.10]
    T -->|rsyslog TCP 514, ayrı ağ| S[logserver]
    S --> L[auth.log]
    L --> P[parse<br/>regex]
    B[baseline.json] --> D
    P --> D[detect<br/>kurallar]
    D --> J[JSON alarmlar]
```

## Girdi, işleme, çıktı
1. **Girdi:** `auth.log` ve `baseline.json` (hesabın son girişi, bilinen IP'leri).
2. **İşleme:** `Accepted` ve `Failed` satırları ayrıştırılır: zaman, sonuç, kullanıcı, IP. Diğer satırlar atlanır.
3. **Çıktı:** Her alarm tek satır JSON: `timestamp`, `source`, `user`, `rule`, `attack_id`, `severity`, `evidence`.

## Kurallar (sözde kod)

```
her giriş satırı için:
    24 saatten eski hatalı denemeleri unut

    eğer Failed:
        denemeyi listeye ekle
        eğer kullanıcı sık denenen adlardan biri:
            ALARM signature_common_username (T1110, low)
        eğer hata sayısı eşiğe (5/10 dk veya 10/24 saat) yeni ulaştıysa:
            ALARM brute_force_attempt (T1110, medium)         # v3
    eğer Accepted:
        eğer son 10 dk'da >= 5 veya 24 saatte >= 10 hata (aynı hesap VEYA aynı IP):
            ALARM success_after_failures (T1110, critical)
        eğer yukarıdaki çıkmadı VE IP bilinmiyor VE 24 saatte >= 3 hata:
            ALARM failures_then_unknown_ip (T1110, high)      # v2
        eğer hesap 90 günden uzun süredir kullanılmamış:
            ALARM dormant_account_login (T1078, critical)
        eğer IP hesabın bilinen IP'lerinde yok:
            ALARM unknown_source_ip (T1133, medium)
        eğer saat 08:00-19:00 dışında:
            ALARM off_hours_login (T1078, medium)
        hesabın son giriş zamanını güncelle
```

## Tasarım kararları
- **Hesaba ve IP'ye göre sayım:** Saldırgan IP değiştirse de hesap sayacı artmaya devam eder.
- **İki zaman penceresi:** Kısa pencere hızlı denemeyi, uzun pencere yavaşlatılmış denemeyi yakalar.
- **Alarm başarılı girişte:** Parola denemesinin işe yaradığı an en kritik andır.

## Bilinen sınırlamalar
- Bilinen IP'den 24 saatte 10'un altında yapılan denemeler hata sayımına takılmaz.
- 24 saatte 3'ten az hata yapan saldırgan hata sayımına takılmaz.
- `baseline.json` elle hazırlanır.
- Doğru parolayla, bilinen IP'den, mesai içinde, aktif hesaba yapılan giriş görünmez.
