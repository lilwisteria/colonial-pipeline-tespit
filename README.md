# Geri Dön ve Durdur: Colonial Pipeline

SSH `auth.log` kayıtlarında ele geçirilmiş hesap kullanımını arayan tespit aracı. Yalnızca izole lab içindir.

## Demo

<div align="center">

https://github.com/user-attachments/assets/https://github.com/user-attachments/assets/1a230449-41df-4737-b2b4-043f0234ffae

</div>

## Demo Akışı

| Adım | Senaryo | Alarm |
|---|---|---|
| 1 | `eski.vpn` için 5 yanlış parola | `brute_force_attempt` 🟡 |
| 2 | Doğru parolayla giriş | `success_after_failures` 🔴 |
| 3 | `detector.py` log'u analiz ediyor | JSON alarmlar |
| 4 | Testler çalışıyor | 5/5 ✅ |

## Mimari

```mermaid
flowchart LR
    A["attacker<br/>172.30.0.50"] -- SSH --> T["target<br/>172.30.0.10"]
    T -- rsyslog --> L[("auth.log")]
    L --> D["detector.py"]
    B[("baseline.json")] --> D
    D --> J["JSON alarm"]





## Kurulum
Python 3.10+ ve Docker gerekir.

    docker compose up -d --build

## Kullanım

    python detector.py --input logs/auth.log
    python -m unittest -v
    python yanlis_pozitif.py
    python yanlis_negatif.py

Her alarm tek satır JSON olarak yazılır.

## Saldırı adımları (lab)

    # PowerShell: 5 hatali deneme
    1..5 | ForEach-Object { docker compose exec attacker sshpass -p yanlis ssh -o StrictHostKeyChecking=no eski.vpn@172.30.0.10 whoami }
    # sonra dogru parola
    docker compose exec attacker sshpass -p Lab-Eski-2021 ssh -o StrictHostKeyChecking=no eski.vpn@172.30.0.10 whoami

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
- `baseline.json` elle hazırlanmış senaryo verisidir.
- 24 saatte 3'ten az hata yapan veya bilinen IP'den 10'un altında deneyen saldırgan hata sayımına takılmaz.
- Sayımlar yalnızca verilen log dosyasıyla sınırlıdır; araç canlı akışı izlemez.
- Bilinen IP'den, mesai içinde, aktif hesapla yapılan giriş alarm üretmez.
