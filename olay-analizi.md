# Olay Analiz Raporu: Colonial Pipeline

## 1. Künye

- **Ad soyad / Yağmur \İnceer / 
- **Olay:** Colonial Pipeline fidye yazılımı saldırısı, Nisan–Mayıs 2021
- **Etkilenen kurum:** Colonial Pipeline (ABD, akaryakıt boru hattı işletmecisi)
- **Zafiyet:** Belirli bir CVE yok. MFA (çok faktörlü doğrulama) istemeyen eski bir VPN profili, ele geçirilmiş bir çalışan parolasıyla kullanıldı.

## 2. Olay zaman çizelgesi

Saldırgan ilk kanıttan yaklaşık 8 gün sonra, fidye yazılımı ortaya çıkınca fark edildi.

| Tarih (2021) | Olay |
| --- | --- |
| 29 Nisan | Eski VPN profiline kullanıcı adı ve parolayla giriş (bilinen en erken iz) |
| 6 Mayıs | Yaklaşık 100 GB veri, iki saatlik bir zaman aralığında çalındı |
| 7 Mayıs | Fidye yazılımı fark edildi, boru hattı durduruldu, Mandiant devreye girdi |
| 7 Mayıs sonrası | 75 bitcoin (yaklaşık 4,4 milyon $) fidye ödendi |
| 12 Mayıs | Boru hattı yeniden çalıştırıldı |
| 7 Haziran | ABD Adalet Bakanlığı fidyenin yaklaşık 63,7 bitcoin’ini geri aldı |

**İlk erişim:** Saldırgan geçerli bir hesapla girdi, bir yazılım açığı kullanmadı. Basın haberlerine göre parola, sızdırılmış parolalardan oluşan bir listede sonradan bulundu; nasıl ele geçirildiği kesin değil.

**Sistemde yapılanlar:** Veri çalındı ve sistemler DarkSide fidye yazılımıyla şifrelendi.

**Fark edilme:** 7 Mayıs’ta fidye yazılımının görülmesiyle. Giriş anında bir alarm üretildiğine dair bilgi yok.

## 3. ATT&CK haritası

| Taktik | Teknik (ID) | Bu olaydaki karşılığı |
| --- | --- | --- |
| Initial Access | External Remote Services (T1133) | İnternetten erişilebilen VPN üzerinden giriş |
| Initial Access | Valid Accounts (T1078) | Eski profile ait geçerli kullanıcı adı ve parola |
| Impact | Data Encrypted for Impact (T1486) | DarkSide ile sistemlerin şifrelenmesi |
| Impact | Financial Theft (T1657) | Fidye talebi ve 75 bitcoin ödeme |

Veri sızdırma da yaşandı (Exfiltration, TA0010), ancak kullanılan teknik bu raporun kaynaklarında belirtilmiyor.

## 4. Tespit fırsatları

**Bırakılan izler:** VPN kimlik doğrulama logunda uzun süredir kullanılmayan bir hesabın girişi; ağda kısa sürede büyük veri çıkışı; uç sistemlerde toplu dosya şifreleme.

**Aracın hedefi:** Kimlik doğrulama logları. Bu iz saldırının ilk adımında oluşur, yani veri çalınmadan önce durdurma fırsatı verir. Lab’da VPN yerine MFA’sız SSH kullanılacak.

| Kural | Tür | ATT&CK |
| --- | --- | --- |
| Uzun süre kullanılmamış hesabın girişi | Davranış | T1078 |
| Bilinmeyen IP veya alışılmadık saatte başarılı giriş | Davranış | T1078, T1133 |
| Art arda başarısız denemelerden sonra başarılı giriş | Eşik | T1110 |
| Listedeki IP veya sık denenen kullanıcı adı | İmza | T1110 |

**Varsayım:** Gerçek olayda parola deneme (brute force) saldırısı olduğuna dair kamuya açık kanıt görülmedi. T1110 kuralları lab senaryosu ve atlatma testi için eklendi.

## Kaynakça

- [Charles Carmakal (Mandiant), ABD Temsilciler Meclisi ifadesi](https://democrats-homeland.house.gov/download/carmakal-testimony-full-69&download=1)
- [TechTarget: Colonial Pipeline hack explained](https://www.techtarget.com/whatis/feature/Colonial-Pipeline-hack-explained-Everything-you-need-to-know)
- [Al Jazeera: Hackers breached Colonial Pipeline with one compromised password](https://www.aljazeera.com/economy/2021/6/4/hackers-breached-colonial-pipeline-with-one-compromised-password)
- [CISA/FBI AA21-131A: DarkSide Ransomware](https://www.cisa.gov/sites/default/files/publications/AA21-131A_Darkside_Ransomware.pdf)
